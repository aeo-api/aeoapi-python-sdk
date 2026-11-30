"""Cursor pagination and v2 run polling."""

from __future__ import annotations

import asyncio
import re
import time
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Mapping
from typing import Any, Final
from urllib.parse import SplitResult, unquote, urlsplit

from aeo_sdk._errors import AeoError, RunTimeoutError
from aeo_sdk._response import Response
from aeo_sdk._v2_generated import VARIANT_REQUIREMENTS

__all__ = [
    "RUN_TERMINAL_STATES",
    "aiter_items",
    "aiter_pages",
    "await_run",
    "items_of",
    "iter_items",
    "iter_pages",
    "wait_for_run",
]

#: Job states after which polling stops: the job will not progress without a new request.
RUN_TERMINAL_STATES: Final = frozenset(
    {"completed", "succeeded", "submitted", "partial", "failed", "cancelled", "rejected", "stale_approval"}
)
#: Paused for a human decision (optimization approval): polling stops by default.
RUN_ACTION_STATES: Final = frozenset({"awaiting_approval"})
MAX_PAGES: Final = 10_000


class PaginationError(AeoError):
    """The server repeated a cursor (a loop) or the page limit was exceeded."""


def items_of(response: Response[Any]) -> list[Any]:
    data = response.data
    if isinstance(data, list):
        return data
    if isinstance(data, Mapping):
        for key in ("items", "rows", "findings"):
            value = data.get(key)
            if isinstance(value, list):
                return value
    return []


def iter_pages(
    fetch: Callable[..., Response[Any]], /, *args: Any, **kwargs: Any
) -> Iterator[Response[Any]]:
    """Call ``fetch`` (an SDK method) repeatedly, following ``meta.next_cursor``.

    The same filters are re-sent with each cursor (the server binds a cursor to its query and
    rejects a change with 400); stops at a ``null`` cursor (terminal page).
    """
    seen: set[str] = set()
    for _ in range(MAX_PAGES):
        response = fetch(*args, **kwargs)
        yield response
        cursor = response.next_cursor
        if cursor is None:
            return
        if cursor in seen:
            raise PaginationError("the API repeated a cursor")
        seen.add(cursor)
        kwargs["cursor"] = cursor
    raise PaginationError("too many pages")


def iter_items(fetch: Callable[..., Response[Any]], /, *args: Any, **kwargs: Any) -> Iterator[Any]:
    for page in iter_pages(fetch, *args, **kwargs):
        yield from items_of(page)


async def aiter_pages(
    fetch: Callable[..., Awaitable[Response[Any]]], /, *args: Any, **kwargs: Any
) -> AsyncIterator[Response[Any]]:
    seen: set[str] = set()
    for _ in range(MAX_PAGES):
        response = await fetch(*args, **kwargs)
        yield response
        cursor = response.next_cursor
        if cursor is None:
            return
        if cursor in seen:
            raise PaginationError("the API repeated a cursor")
        seen.add(cursor)
        kwargs["cursor"] = cursor
    raise PaginationError("too many pages")


async def aiter_items(
    fetch: Callable[..., Awaitable[Response[Any]]], /, *args: Any, **kwargs: Any
) -> AsyncIterator[Any]:
    async for page in aiter_pages(fetch, *args, **kwargs):
        for item in items_of(page):
            yield item


def _origin(parts: SplitResult) -> tuple[str, str | None, int]:
    port = parts.port or (443 if parts.scheme == "https" else 80)
    return parts.scheme, parts.hostname, port


def _run_id(base_url: str, target: str) -> str:
    base = urlsplit(base_url)
    if target.startswith("/") or "://" in target:
        path = urlsplit(target)
        if path.netloc and (path.username or path.password or _origin(path) != _origin(base)):
            raise ValueError("Use a poll URL on the configured API origin.")
        if path.query or path.fragment or (path.scheme and not path.netloc):
            raise ValueError("Use a poll URL for a run.")
        prefix = base.path.rstrip("/") + "/v2/runs/"
        if not path.path.startswith(prefix):
            raise ValueError("Use a poll URL for a run.")
        target = unquote(path.path.removeprefix(prefix))
    kind, _, rest = target.partition(":")
    allowed = {
        selector.value
        for variant in VARIANT_REQUIREMENTS["v2GetRunsRunId"]
        for selector in variant.selectors
        if selector.source == "path" and selector.qualified
    } - {"estimate"}
    if kind not in allowed or not re.fullmatch(r"[a-zA-Z0-9.:-]{1,180}", rest):
        raise ValueError("Use a qualified run ID or its poll URL.")
    return target


def _stops(run_id: str, run: Mapping[str, Any], stop_on_action: bool) -> bool:
    if run_id.startswith("analyst:"):
        return bool(run.get("report_id"))
    if run_id.startswith("saved_check:"):
        run = run["check"]
    state = run.get("state", run.get("status"))
    return state in RUN_TERMINAL_STATES or (stop_on_action and state in RUN_ACTION_STATES)


def wait_for_run(
    client: Any,
    target: str,
    *,
    brand_id: str | None = None,
    timeout: float = 600.0,
    initial_interval: float = 1.0,
    max_interval: float = 30.0,
    factor: float = 1.6,
    stop_on_action: bool = True,
    sleep: Callable[[float], None] = time.sleep,
    clock: Callable[[], float] = time.monotonic,
) -> Mapping[str, Any]:
    """Read a v2 run until it reaches a terminal state or needs approval."""
    run_id = _run_id(client.base_url, target)
    query = {"brand_id": brand_id} if brand_id is not None else {}
    deadline = clock() + timeout
    interval = initial_interval
    current: Mapping[str, Any] = client.v2_get_runs_run_id(run_id, **query).data
    while not _stops(run_id, current, stop_on_action):
        if clock() + interval > deadline:
            raise RunTimeoutError(current)
        sleep(interval)
        interval = min(max_interval, interval * factor)
        current = client.v2_get_runs_run_id(run_id, **query).data
    return current


async def await_run(
    client: Any,
    target: str,
    *,
    brand_id: str | None = None,
    timeout: float = 600.0,
    initial_interval: float = 1.0,
    max_interval: float = 30.0,
    factor: float = 1.6,
    stop_on_action: bool = True,
    sleep: Callable[[float], Awaitable[Any]] = asyncio.sleep,
    clock: Callable[[], float] = time.monotonic,
) -> Mapping[str, Any]:
    """Asynchronously wait for a v2 run."""
    run_id = _run_id(client.base_url, target)
    query = {"brand_id": brand_id} if brand_id is not None else {}
    deadline = clock() + timeout
    interval = initial_interval
    current: Mapping[str, Any] = (await client.v2_get_runs_run_id(run_id, **query)).data
    while not _stops(run_id, current, stop_on_action):
        if clock() + interval > deadline:
            raise RunTimeoutError(current)
        await sleep(interval)
        interval = min(max_interval, interval * factor)
        current = (await client.v2_get_runs_run_id(run_id, **query)).data
    return current
