"""Sync and async clients: one typed method per launch operation (generated mixins)."""

from __future__ import annotations

import asyncio
import random
import time
from collections.abc import Callable, Mapping
from typing import Any

import httpx

from aeo_sdk._core import (
    Prepared,
    RetryPolicy,
    check_status,
    error_from,
    parse_body,
    prepare,
    should_retry,
    validate_api_key,
    validate_base_url,
)
from aeo_sdk._errors import AeoApiError, AeoTransportError
from aeo_sdk._response import Response
from aeo_sdk._v2_generated import V2AsyncOperations, V2SyncOperations

__all__ = ["AeoClient", "AsyncAeoClient"]

DEFAULT_TIMEOUT = httpx.Timeout(connect=5.0, read=30.0, write=30.0, pool=5.0)


class _Base:
    def __init__(
        self,
        api_key: str,
        *,
        base_url: str,
        retry: RetryPolicy | None = None,
        rng: random.Random | None = None,
    ) -> None:
        self._api_key = validate_api_key(api_key)
        self._base_url = validate_base_url(base_url)
        self._retry = retry or RetryPolicy()
        self._rng = rng or random.Random()  # noqa: S311 - jitter, not security

    @property
    def base_url(self) -> str:
        return self._base_url

    def __repr__(self) -> str:  # never show the key
        return f"{type(self).__name__}(base_url={self._base_url!r})"

    def _prepare(self, operation_id: str, kwargs: Mapping[str, Any]) -> Prepared:
        return prepare(
            self._base_url,
            self._api_key,
            operation_id,
            path=kwargs.get("path") or {},
            query=kwargs.get("query") or {},
            body=kwargs.get("body"),
            idempotency_key=kwargs.get("idempotency_key"),
            if_match=kwargs.get("if_match"),
            hubspot_access_token=kwargs.get("hubspot_access_token"),
        )

    def _delay(self, prepared: Prepared, attempt: int, error: AeoApiError | None) -> float | None:
        """Seconds to sleep before the next attempt, or ``None`` to stop and raise."""
        if not prepared.retry_safe or attempt >= self._retry.max_retries:
            return None
        if error is None:  # transport failure
            return self._retry.backoff(attempt, self._rng)
        wait = should_retry(error, self._retry)
        if wait is None:
            return None
        return self._retry.backoff(attempt, self._rng) if wait < 0 else wait

    @staticmethod
    def _result(prepared: Prepared, response: httpx.Response) -> Response[Any]:
        if not check_status(prepared, response.status_code):
            raise error_from(response.status_code, response.headers, response.content)
        media_type = response.headers.get("content-type", "").split(";", 1)[0].strip().lower()
        try:
            body = response.text if media_type == "text/csv" else parse_body(response.content)
        except ValueError as exc:
            msg = "the API returned a non-JSON success response"
            raise AeoTransportError(msg) from exc
        return Response(status=response.status_code, body=body, headers=response.headers)


class AeoClient(_Base, V2SyncOperations):
    """Synchronous client. ``transport`` lets tests route requests without a network."""

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str,
        timeout: httpx.Timeout = DEFAULT_TIMEOUT,
        retry: RetryPolicy | None = None,
        transport: httpx.BaseTransport | None = None,
        sleep: Callable[[float], None] = time.sleep,
        rng: random.Random | None = None,
    ) -> None:
        super().__init__(api_key, base_url=base_url, retry=retry, rng=rng)
        self._http = httpx.Client(timeout=timeout, transport=transport, follow_redirects=False)
        self._sleep = sleep

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> AeoClient:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def _call(self, operation_id: str, **kwargs: Any) -> Response[Any]:
        prepared = self._prepare(operation_id, kwargs)
        attempt = 0
        while True:
            try:
                response = self._http.request(
                    prepared.method,
                    prepared.url,
                    params=tuple(prepared.params),
                    headers=prepared.headers,
                    content=prepared.content,
                )
            except httpx.TransportError:
                delay = self._delay(prepared, attempt, None)
                if delay is None:
                    msg = "The request could not reach the API."
                    raise AeoTransportError(msg) from None
            else:
                try:
                    return self._result(prepared, response)
                except AeoApiError as error:
                    delay = self._delay(prepared, attempt, error)
                    if delay is None:
                        raise
            self._sleep(delay)
            attempt += 1


class AsyncAeoClient(_Base, V2AsyncOperations):
    """Asynchronous client (``httpx.AsyncClient``)."""

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str,
        timeout: httpx.Timeout = DEFAULT_TIMEOUT,
        retry: RetryPolicy | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
        sleep: Callable[[float], Any] = asyncio.sleep,
        rng: random.Random | None = None,
    ) -> None:
        super().__init__(api_key, base_url=base_url, retry=retry, rng=rng)
        self._http = httpx.AsyncClient(timeout=timeout, transport=transport, follow_redirects=False)
        self._sleep = sleep

    async def aclose(self) -> None:
        await self._http.aclose()

    async def __aenter__(self) -> AsyncAeoClient:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.aclose()

    async def _call(self, operation_id: str, **kwargs: Any) -> Response[Any]:
        prepared = self._prepare(operation_id, kwargs)
        attempt = 0
        while True:
            try:
                response = await self._http.request(
                    prepared.method,
                    prepared.url,
                    params=tuple(prepared.params),
                    headers=prepared.headers,
                    content=prepared.content,
                )
            except httpx.TransportError:
                delay = self._delay(prepared, attempt, None)
                if delay is None:
                    msg = "The request could not reach the API."
                    raise AeoTransportError(msg) from None
            else:
                try:
                    return self._result(prepared, response)
                except AeoApiError as error:
                    delay = self._delay(prepared, attempt, error)
                    if delay is None:
                        raise
            await self._sleep(delay)
            attempt += 1
