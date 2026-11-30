"""Typed errors for the contract ``Error`` body (``code``, ``message``, ``request_id``...)."""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any, ClassVar

__all__ = [
    "AeoApiError",
    "AeoError",
    "AeoTransportError",
    "ConflictError",
    "FeatureUnavailableError",
    "ForbiddenError",
    "InternalError",
    "InvalidRequestError",
    "NotFoundError",
    "PreconditionFailedError",
    "QuotaExceededError",
    "RateLimitedError",
    "RunTimeoutError",
    "SourceUnavailableError",
    "UnauthenticatedError",
    "ValidationError",
    "error_from",
]


class AeoError(Exception):
    """Base for every SDK error."""


class AeoTransportError(AeoError):
    """The request could not be sent or no response was received (after any retries)."""


class RunTimeoutError(AeoError):
    """Polling timed out before the run reached a stopping state."""

    def __init__(self, run: Mapping[str, Any]) -> None:
        super().__init__("The run was still active at the deadline.")
        self.run = run


class AeoApiError(AeoError):
    """An error response. ``code`` is the contract code (``None`` if the body was not an Error)."""

    code_value: ClassVar[str | None] = None

    def __init__(
        self,
        status: int,
        *,
        code: str | None,
        message: str,
        request_id: str | None,
        retryable: bool,
        field_errors: list[dict[str, str]] | None = None,
        retry_after: int | None = None,
    ) -> None:
        super().__init__(f"HTTP {status} {code or 'error'}: {message}")
        self.status = status
        self.code = code
        self.message = message
        self.request_id = request_id
        self.retryable = retryable
        self.field_errors = field_errors or []
        self.retry_after = retry_after


class InvalidRequestError(AeoApiError):
    code_value = "invalid_request"


class UnauthenticatedError(AeoApiError):
    code_value = "unauthenticated"


class QuotaExceededError(AeoApiError):
    code_value = "quota_exceeded"


class ForbiddenError(AeoApiError):
    code_value = "forbidden"


class NotFoundError(AeoApiError):
    code_value = "not_found"


class ConflictError(AeoApiError):
    code_value = "conflict"


class PreconditionFailedError(AeoApiError):
    code_value = "precondition_failed"


class ValidationError(AeoApiError):
    code_value = "validation_error"


class RateLimitedError(AeoApiError):
    code_value = "rate_limited"


class SourceUnavailableError(AeoApiError):
    code_value = "source_pending"


class FeatureUnavailableError(AeoApiError):
    """The capability is not available (release, plan, provider or quota): read ``message``."""

    code_value = "feature_not_offered"


class InternalError(AeoApiError):
    code_value = "internal_error"


_BY_CODE: dict[str, type[AeoApiError]] = {
    cls.code_value: cls
    for cls in (
        InvalidRequestError,
        UnauthenticatedError,
        QuotaExceededError,
        ForbiddenError,
        NotFoundError,
        ConflictError,
        PreconditionFailedError,
        ValidationError,
        RateLimitedError,
        SourceUnavailableError,
        FeatureUnavailableError,
        InternalError,
    )
    if cls.code_value is not None
}


def retry_after_seconds(headers: Mapping[str, str]) -> int | None:
    raw = headers.get("retry-after")
    if raw is None or not raw.strip().isdigit():
        return None  # HTTP-date values are not used by this API; ignore anything else
    return int(raw.strip())


def error_from(status: int, headers: Mapping[str, str], content: bytes) -> AeoApiError:
    """Build the typed error for a non-success response (never raises)."""
    retry_after = retry_after_seconds(headers)
    try:
        body: Any = json.loads(content) if content else None
    except ValueError:
        body = None
    if isinstance(body, Mapping) and isinstance(body.get("code"), str):
        code = str(body["code"])
        cls = _BY_CODE.get(code, AeoApiError)
        raw_fields = body.get("field_errors")
        fields = [
            {"field": str(f.get("field", "")), "message": str(f.get("message", ""))}
            for f in (raw_fields if isinstance(raw_fields, list) else [])
            if isinstance(f, Mapping)
        ]
        return cls(
            status,
            code=code,
            message=str(body.get("message", "")),
            request_id=body.get("request_id") if isinstance(body.get("request_id"), str) else None,
            retryable=body.get("retryable") is True,
            field_errors=fields,
            retry_after=retry_after,
        )
    return AeoApiError(
        status,
        code=None,
        message="unexpected non-contract error response",
        request_id=headers.get("x-request-id"),
        retryable=status in (429, 502, 503, 504),
        retry_after=retry_after,
    )
