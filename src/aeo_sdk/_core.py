"""Request building and the retry policy shared by the sync and async clients."""

from __future__ import annotations

import json
import random
import re
import uuid
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from typing import Any, Final
from urllib.parse import quote, urlsplit

from aeo_sdk._errors import AeoApiError, error_from
from aeo_sdk._operation import OperationSpec
from aeo_sdk._v2_generated import OPERATIONS as V2_OPERATIONS
from aeo_sdk._v2_generated import VARIANT_REQUIREMENTS, VariantRequirements, VariantSelector

__all__ = ["Prepared", "RetryPolicy", "prepare", "should_retry"]

_IF_MATCH: Final = re.compile(r'^"[0-9]+"$')
_KEY: Final = re.compile(r"^[\x21-\x7e]{8,128}$")  # visible ASCII, contract length 8-128
try:
    USER_AGENT = f"aeo-sdk-python/{version('aeo-sdk')}"
except PackageNotFoundError:
    USER_AGENT = "aeo-sdk-python"


@dataclass(frozen=True, slots=True)
class RetryPolicy:
    """Bounded retries for idempotent or keyed requests only.

    The client makes up to ``max_retries`` extra attempts. For 429 and 503 responses, it
    honours ``Retry-After`` up to ``max_retry_after`` seconds and raises the error for longer waits.
    Other retryable failures back off exponentially with full jitter up to ``max_backoff``.
    """

    max_retries: int = 2
    base_backoff: float = 0.5
    max_backoff: float = 8.0
    max_retry_after: int = 60

    def __post_init__(self) -> None:
        if not 0 <= self.max_retries <= 10:
            msg = "max_retries must be 0-10"
            raise ValueError(msg)

    def backoff(self, attempt: int, rng: random.Random) -> float:
        ceiling = min(self.max_backoff, self.base_backoff * (2**attempt))
        return rng.uniform(0, ceiling)


@dataclass(frozen=True, slots=True)
class Prepared:
    spec: OperationSpec
    method: str
    url: str
    params: list[tuple[str, str]]
    headers: dict[str, str] = field(repr=False)
    content: bytes | None = field(repr=False)
    #: Safe to resend: GET, or a mutation carrying its (fixed) Idempotency-Key.
    retry_safe: bool


def validate_base_url(base_url: str) -> str:
    parts = urlsplit(base_url)
    loopback = parts.hostname in {"localhost", "127.0.0.1", "::1", "testserver"}
    if parts.scheme != "https" and not (parts.scheme == "http" and loopback):
        msg = "base_url must be https (http only for loopback/testing)"
        raise ValueError(msg)
    if not parts.hostname or parts.username or parts.password or parts.query or parts.fragment:
        msg = "base_url must be a plain origin such as https://api.example.com"
        raise ValueError(msg)
    return base_url.rstrip("/")


def validate_api_key(api_key: str) -> str:
    if not api_key or any(c.isspace() for c in api_key) or len(api_key) > 512:
        msg = "api_key must be a non-empty token without whitespace"
        raise ValueError(msg)
    return api_key


def _query_value(value: Any) -> list[str]:
    if isinstance(value, bool):
        return ["true" if value else "false"]
    if isinstance(value, datetime):
        if value.tzinfo is None or value.utcoffset() is None:
            msg = "datetime query values must be timezone-aware"
            raise ValueError(msg)
        return [value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")]
    if isinstance(value, str | int | float):
        return [str(value)]
    if isinstance(value, Sequence):
        out: list[str] = []
        for item in value:
            out.extend(_query_value(item))
        return out
    msg = f"unsupported query value type {type(value).__name__}"
    raise TypeError(msg)


def if_match_header(value: str | int) -> str:
    header = f'"{value}"' if isinstance(value, int) and not isinstance(value, bool) else str(value)
    if isinstance(value, str) and value.isdigit():
        header = f'"{value}"'
    if not _IF_MATCH.fullmatch(header):
        msg = 'if_match must be a revision number or an ETag like "3"'
        raise ValueError(msg)
    return header


def _selected_variant(
    operation_id: str, path: Mapping[str, str], query: Mapping[str, Any], body: Any
) -> VariantRequirements | None:
    channels = {
        "body": body if isinstance(body, Mapping) else {},
        "query": query,
        "path": path,
        "identity": path,
    }

    def matches(selector: VariantSelector) -> bool:
        value = channels[selector.source].get(selector.name)
        if value is None and (selector.source != "body" or selector.name not in channels["body"]):
            value = selector.default
        if (selector.qualified or selector.source == "identity") and isinstance(value, str):
            kind, separator, identity = value.partition(":")
            value = kind if separator and identity else None
        if isinstance(selector.value, str):
            return isinstance(value, str) and value == selector.value
        return value is selector.value

    return next(
        (
            variant
            for variant in VARIANT_REQUIREMENTS.get(operation_id, ())
            if all(matches(selector) for selector in variant.selectors)
        ),
        None,
    )


def prepare(
    base_url: str,
    api_key: str,
    operation_id: str,
    *,
    path: Mapping[str, str],
    query: Mapping[str, Any],
    body: Any,
    idempotency_key: str | None,
    if_match: str | int | None,
    hubspot_access_token: str | None = None,
) -> Prepared:
    spec = V2_OPERATIONS.get(operation_id)
    if spec is None:
        raise ValueError("Unknown API operation.")
    variant = _selected_variant(operation_id, path, query, body)
    required_query = variant.required_query if variant else spec.required_query
    idempotency_required = variant.idempotency_key is True if variant else spec.idempotency_key
    idempotency_optional = (
        variant.idempotency_key is False if variant else spec.optional_idempotency_key
    )
    revision_required = variant.if_match is True if variant else spec.if_match
    revision_optional = variant.if_match is False if variant else spec.optional_if_match
    url_path = spec.path
    for name in spec.path_params:
        value = path.get(name)
        if not isinstance(value, str) or not value:
            msg = f"{name} is required"
            raise ValueError(msg)
        url_path = url_path.replace("{" + name + "}", quote(value, safe=""))
    unknown = set(query) - set(spec.query_params)
    if unknown:
        msg = f"unknown query parameters for {operation_id}: {sorted(unknown)}"
        raise TypeError(msg)
    params: list[tuple[str, str]] = []
    for name in spec.query_params:
        value = query.get(name)
        if value is None:
            if name in required_query:
                msg = f"{name} is required"
                raise ValueError(msg)
            continue
        params.extend((name, v) for v in _query_value(value))
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "application/json",
        "User-Agent": USER_AGENT,
    }
    content: bytes | None = None
    if spec.has_body:
        if body is None:
            msg = f"{operation_id} requires a body"
            raise ValueError(msg)
        content = json.dumps(body, separators=(",", ":"), default=_json_default).encode()
        headers["Content-Type"] = "application/json"
    if variant and variant.hubspot_access_token is True and hubspot_access_token is None:
        raise ValueError("A HubSpot credential is required.")
    if hubspot_access_token is not None:
        allowed = variant is not None and variant.hubspot_access_token is not None
        if not allowed or not re.fullmatch(r"[!-~]{1,4096}", hubspot_access_token):
            raise ValueError("Invalid HubSpot credential or operation.")
        headers["X-HubSpot-Access-Token"] = hubspot_access_token
    if idempotency_required or (idempotency_optional and idempotency_key is not None):
        key = idempotency_key if idempotency_key is not None else str(uuid.uuid4())
        if not _KEY.fullmatch(key):
            msg = "idempotency_key must be 8-128 visible ASCII characters"
            raise ValueError(msg)
        headers["Idempotency-Key"] = key  # fixed for every retry of this call
    if revision_required or (revision_optional and if_match is not None):
        if if_match is None:
            msg = f"{operation_id} requires if_match (the current revision)"
            raise ValueError(msg)
        headers["If-Match"] = if_match_header(if_match)
    return Prepared(
        spec=spec,
        method=spec.method,
        url=base_url + url_path,
        params=params,
        headers=headers,
        content=content,
        retry_safe=spec.method == "GET" or idempotency_required,
    )


def _json_default(value: Any) -> Any:
    if isinstance(value, datetime):
        return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
    msg = f"cannot serialise {type(value).__name__}"
    raise TypeError(msg)


def should_retry(error: AeoApiError, policy: RetryPolicy) -> float | None:
    """Seconds to wait before retrying or ``None`` if the caller should raise the error."""
    if error.status not in (429, 503) or not (error.status == 429 or error.retryable):
        return None
    if error.retry_after is not None:
        return float(error.retry_after) if error.retry_after <= policy.max_retry_after else None
    return -1.0  # retryable without a hint: caller uses the backoff schedule


def check_status(prepared: Prepared, status: int) -> bool:
    return status in prepared.spec.success_statuses


def parse_body(content: bytes) -> Any:
    return json.loads(content) if content else None


__all__ += ["check_status", "error_from", "parse_body", "validate_api_key", "validate_base_url"]
