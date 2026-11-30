"""The Python SDK against local example responses (httpx.MockTransport; no network)."""

from __future__ import annotations

# ruff: noqa: PT018, E501, S311
import asyncio
import random
from datetime import datetime, timezone
from importlib.metadata import version
from typing import Any

import aeo_sdk
import httpx
import pytest

from tests.support import BASE, KEY, SpecServer, error, examples


def _client(server: SpecServer, **kw: Any) -> Any:
    sleeps: list[float] = kw.pop("sleeps", [])
    return aeo_sdk.AeoClient(KEY, base_url=BASE, transport=server.transport(), sleep=sleeps.append,
                           rng=random.Random(0), **kw)  # fmt: skip


def test_sync_and_async_clients_round_trip_v2_examples() -> None:
    module = aeo_sdk
    server = SpecServer()
    response = _client(server).v2_post_brands(examples()["createBrand"].request)
    [request] = server.requests
    assert (request.method, request.url.path) == ("POST", "/v2/brands")
    assert request.headers["authorization"] == f"Bearer {KEY}"
    assert request.headers["user-agent"] == f"aeo-sdk-python/{version('aeo-sdk')}"
    assert request.headers.get("idempotency-key")
    assert response.body == examples()["createBrand"].body

    async def run() -> None:
        async with module.AsyncAeoClient(
            KEY, base_url=BASE, transport=server.transport()
        ) as client:
            response = await client.v2_get_account(view="usage")
            assert response.body == examples()["getUsage"].body

    asyncio.run(run())


def test_idempotency_key_is_generated_once_and_reused_across_retries() -> None:
    server = SpecServer(script=[error(429, "rate_limited", True, {"retry-after": "2"}),
                                error(503, "source_pending", True)])  # fmt: skip
    sleeps: list[float] = []
    client = _client(server, sleeps=sleeps)
    client.v2_post_brands(examples()["createBrand"].request)
    keys = {r.headers["idempotency-key"] for r in server.requests}
    assert len(server.requests) == 3 and len(keys) == 1
    assert sleeps[0] == 2.0 and 0 <= sleeps[1] <= 1.0  # Retry-After honoured, then jittered backoff
    server2 = SpecServer()
    _client(server2).v2_post_brands(
        examples()["createBrand"].request, idempotency_key="caller-key-0001"
    )
    assert server2.requests[0].headers["idempotency-key"] == "caller-key-0001"
    with pytest.raises(ValueError, match="idempotency_key"):
        _client(SpecServer()).v2_post_brands({}, idempotency_key="short")


def test_non_retryable_errors_and_long_waits_are_returned() -> None:
    module = aeo_sdk
    server = SpecServer(script=[error(503, "feature_not_offered", False, {"retry-after": "86400"})])
    with pytest.raises(module.FeatureUnavailableError) as err:
        _client(server).v2_get_account()
    assert err.value.retry_after == 86400 and not err.value.retryable and len(server.requests) == 1
    long = SpecServer(script=[error(429, "rate_limited", True, {"retry-after": "3600"})])
    with pytest.raises(module.RateLimitedError):
        _client(long).v2_get_account(view="usage")
    assert len(long.requests) == 1
    capped = SpecServer(script=[error(503, "source_pending", True)] * 5)
    with pytest.raises(module.SourceUnavailableError):
        _client(capped, retry=module.RetryPolicy(max_retries=2)).v2_get_account(view="usage")
    assert len(capped.requests) == 3


def test_typed_errors_carry_contract_fields() -> None:
    module = aeo_sdk
    server = SpecServer(
        script=[
            error(
                422,
                "validation_error",
                False,
                field_errors=[{"field": "name", "message": "Field required."}],
            )
        ]
    )
    with pytest.raises(module.ValidationError) as err:
        _client(server).v2_get_account(view="usage")
    assert err.value.field_errors == [{"field": "name", "message": "Field required."}]
    assert err.value.request_id == "00000000-0000-4000-8000-000000000001"
    odd = SpecServer(script=[lambda r: httpx.Response(502, text="<html>bad gateway</html>")])
    with pytest.raises(module.AeoApiError) as raw:
        _client(odd, retry=module.RetryPolicy(max_retries=0)).v2_get_account(view="usage")
    assert raw.value.code is None and raw.value.status == 502


def test_transport_errors_retry_only_when_safe_then_raise() -> None:
    module = aeo_sdk

    def boom(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("down", request=request)

    server = SpecServer(script=[boom, boom, boom])
    with pytest.raises(module.AeoTransportError) as err:
        _client(server).v2_get_account(view="usage")
    assert len(server.requests) == 3 and KEY not in str(err.value)


def test_query_encoding_if_match_and_validation() -> None:
    module = aeo_sdk
    server = SpecServer()
    client = _client(server)
    client.v2_get_analytics_dataset("visibility", brand_id="b", start_at=datetime(2026, 11, 1, tzinfo=timezone.utc), end_at="2026-11-02T00:00:00Z",
                          group_by=["date", "source"], limit=5)  # fmt: skip
    params = server.requests[0].url.params
    assert params.get_list("group_by") == ["date", "source"]
    assert params["start_at"] == "2026-11-01T00:00:00Z" and params["limit"] == "5"
    client.v2_get_brands(include_archived=True)
    assert server.requests[1].url.params["include_archived"] == "true"
    client.v2_patch_brands_brand_id(
        "id/with slash", {"section": "brand", "action": "update"}, if_match='"7"'
    )
    assert server.requests[2].url.raw_path.decode().startswith("/v2/brands/id%2Fwith%20slash")
    assert server.requests[2].headers["if-match"] == '"7"'
    for bad in ("W/x", '"a"', -1):
        with pytest.raises(ValueError, match="if_match"):
            client.v2_patch_brands_brand_id(
                "x", {"section": "brand", "action": "update"}, if_match=bad
            )
    with pytest.raises(ValueError, match="timezone"):
        client.v2_get_account(view="usage", period_start=datetime(2026, 11, 1))
    with pytest.raises(ValueError, match="https"):
        module.AeoClient(KEY, base_url="http://api.example.test")
    with pytest.raises(ValueError, match="api_key"):
        module.AeoClient("bad key", base_url=BASE)
    assert KEY not in repr(client)


def _page(items: list[int], cursor: str | None) -> Any:
    body = {"data": {"view": "brands", "items": items}, "meta": {"next_cursor": cursor}}
    return lambda _r: httpx.Response(200, json=body)


def test_pagination_follows_cursors_with_the_same_filters() -> None:
    module = aeo_sdk
    server = SpecServer(script=[_page([1, 2], "c1"), _page([3], "c2"), _page([], None)])
    client = _client(server)
    assert list(module.iter_items(client.v2_get_brands, limit=2, q="acme")) == [1, 2, 3]
    assert [r.url.params.get("cursor") for r in server.requests] == [None, "c1", "c2"]
    assert all(
        r.url.params["q"] == "acme" and r.url.params["limit"] == "2" for r in server.requests
    )
    loop = SpecServer(script=[_page([1], "same"), _page([2], "same")])
    with pytest.raises(module.AeoError, match="repeated"):
        list(module.iter_pages(_client(loop).v2_get_brands))


def test_async_pagination() -> None:
    module = aeo_sdk

    async def run() -> list[int]:
        server = SpecServer(script=[_page([1], "c1"), _page([2], None)])
        client = module.AsyncAeoClient(KEY, base_url=BASE, transport=server.transport())
        return [item async for item in module.aiter_items(client.v2_get_brands)]

    assert asyncio.run(run()) == [1, 2]


def _job(state: str, **extra: Any) -> dict[str, Any]:
    base = dict(examples()["getJob"].body["data"])
    return {**base, "state": state, **extra}


def _job_response(job: dict[str, Any]) -> Any:
    return lambda _r: httpx.Response(
        200, json={"data": job, "meta": examples()["getJob"].body["meta"]}
    )


@pytest.mark.parametrize(
    "final", ["completed", "partial", "failed", "cancelled", "rejected", "stale_approval"]
)
def test_wait_for_run_stops_on_every_terminal_state(final: str) -> None:
    module = aeo_sdk
    server = SpecServer(script=[_job_response(_job("running")), _job_response(_job(final))])
    sleeps: list[float] = []
    job = module.wait_for_run(
        _client(server),
        "job:00000000-0000-4000-8000-0000000000aa",
        sleep=sleeps.append,
        initial_interval=1,
        factor=2,
    )
    assert job["state"] == final and sleeps == [1]
    assert all(r.method == "GET" for r in server.requests)


def test_wait_for_run_accepts_same_origin_url_and_rejects_foreign_urls_and_estimates() -> None:
    module = aeo_sdk
    target = "audit:00000000-0000-4000-8000-0000000000aa"
    server = SpecServer(script=[_job_response(_job("completed"))])
    assert module.wait_for_run(_client(server), f"{BASE}/v2/runs/{target}")["state"] == "completed"
    assert server.requests[0].url.path == f"/v2/runs/{target}"
    for invalid in (f"https://foreign.example/v2/runs/{target}", "estimate:" + "a" * 64):
        with pytest.raises(ValueError, match="Use a "):
            module.wait_for_run(_client(server), invalid)
    assert len(server.requests) == 1
    paused = SpecServer(script=[_job_response(_job("awaiting_approval"))])
    assert module.wait_for_run(_client(paused), target)["state"] == "awaiting_approval"
    stuck = SpecServer(script=[_job_response(_job("running"))])
    with pytest.raises(module.RunTimeoutError):
        module.wait_for_run(_client(stuck), target, timeout=0)


@pytest.mark.parametrize(
    ("kind", "final"), [("managed", "succeeded"), ("brave_submit", "submitted"), ("brave_submit", "failed")]
)
def test_wait_helpers_read_status_field(kind: str, final: str) -> None:
    module = aeo_sdk
    target = f"{kind}:00000000-0000-4000-8000-0000000000aa"
    server = SpecServer(script=[_job_response({"status": final}) for _ in range(2)])
    assert module.wait_for_run(_client(server), target, timeout=0)["status"] == final

    async def run() -> None:
        async with module.AsyncAeoClient(
            KEY, base_url=BASE, transport=server.transport()
        ) as client:
            assert (await module.await_run(client, target, timeout=0))["status"] == final

    asyncio.run(run())
    assert [r.url.path for r in server.requests] == [f"/v2/runs/{target}"] * 2


def test_wait_for_brand_scoped_runs() -> None:
    brand = "00000000-0000-4000-8000-0000000000aa"
    saved = {"check": {"state": "completed"}}
    report = {"workflow": "explain_visibility_change", "report_id": "report-1"}
    server = SpecServer(script=[
        _job_response({"check": {"state": "running"}}), _job_response(saved), _job_response(report)
    ])
    client = _client(server)
    assert aeo_sdk.wait_for_run(client, f"saved_check:{brand}", brand_id=brand, sleep=lambda _: None) == saved
    assert aeo_sdk.wait_for_run(client, f"analyst:report.{brand}.2026-09.2026-10", brand_id=brand, timeout=0) == report
    assert [r.url.params["brand_id"] for r in server.requests] == [brand] * 3
