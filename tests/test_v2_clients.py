"""Check v2 methods against the contract and verify their offline request shapes."""

from __future__ import annotations

import asyncio
import json
from typing import Literal, get_type_hints

import aeo_sdk
import httpx
import pytest
from typing_extensions import NotRequired

from tests.support import BASE, KEY


def test_v2_sdk_exports_optional_citation_status() -> None:
    model = aeo_sdk.RunCitationProgress
    assert get_type_hints(model, include_extras=True) == {
        "citation_status": NotRequired[Literal["in_progress", "completed"]],
    }


def test_v2_headers_and_neutral_estimate_source() -> None:
    requests: list[httpx.Request] = []

    def handle(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(200, json={"data": {}, "meta": {}})

    body = {
        "workflow": "managed",
        "estimate": True,
        "brand_id": "00000000-0000-4000-8000-000000000001",
        "market": {"country": "US", "language": "en"},
        "sources": [{"platform": "bing", "mode": "ui_normal", "provider": "collector_c"}],
    }
    patch = {"section": "brand", "action": "update", "aliases": ["Example Brand"]}
    with aeo_sdk.AeoClient(KEY, base_url=BASE, transport=httpx.MockTransport(handle)) as client:
        client.v2_post_runs(body, idempotency_key="fixture-estimate")
        client.v2_patch_brands_brand_id(
            "brand/id", patch, if_match=3, idempotency_key="fixture-key"
        )
    first, second = requests
    assert first.url.path == "/v2/runs"
    assert first.headers["idempotency-key"] == "fixture-estimate"
    assert json.loads(first.content) == body
    assert second.url.raw_path == b"/v2/brands/brand%2Fid"
    assert second.headers["if-match"] == '"3"'
    assert second.headers["idempotency-key"] == "fixture-key"
    assert json.loads(second.content) == patch


def test_async_v2_query_arrays_csv_and_required_options() -> None:
    requests: list[httpx.Request] = []
    brand_id = "00000000-0000-4000-8000-000000000001"

    def handle(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        if request.url.path == "/v2/prompts":
            return httpx.Response(200, headers={"content-type": "text/csv"}, text="id\na\n")
        return httpx.Response(200, json={"data": []})

    async def run() -> None:
        async with aeo_sdk.AsyncAeoClient(
            KEY, base_url=BASE, transport=httpx.MockTransport(handle)
        ) as client:
            exported = await client.v2_get_prompts(view="export", format="csv", brand_id=brand_id)
            assert exported.body == "id\na\n"
            await client.v2_get_analytics_dataset(
                "attribution",
                brand_id=brand_id,
                start_at="2026-11-01T00:00:00Z",
                end_at="2026-11-02T00:00:00Z",
                group_by=("country", "language"),
            )
            with pytest.raises(TypeError, match="brand_id"):
                await client.v2_get_analytics_dataset("attribution")

    asyncio.run(run())
    assert len(requests) == 2
    assert requests[0].url.params["format"] == "csv"
    assert requests[0].url.params["brand_id"] == brand_id
    assert requests[1].url.path == "/v2/analytics/attribution"
    assert requests[1].url.params.get_list("group_by") == ["country", "language"]


def test_v2_sdk_checks_a_draft_revision_through_existing_methods() -> None:
    requests: list[httpx.Request] = []
    brand_id = "00000000-0000-4000-8000-000000000001"
    draft_id = "00000000-0000-4000-8000-000000000002"
    estimate_id = "00000000-0000-4000-8000-000000000003"
    workflow = "check_draft_accuracy"
    run_id = f"{workflow}:{estimate_id}"

    def handle(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        starts_run = request.method == "POST" and not json.loads(request.content).get("estimate")
        status = 202 if starts_run else 200
        return httpx.Response(status, json={"data": {}})

    with aeo_sdk.AeoClient(KEY, base_url=BASE, transport=httpx.MockTransport(handle)) as client:
        client.v2_post_runs(
            {
                "workflow": workflow,
                "estimate": True,
                "brand_id": brand_id,
                "draft_id": draft_id,
                "draft_revision": 2,
            }
        )
        client.v2_post_runs(
            {
                "workflow": workflow,
                "brand_id": brand_id,
                "estimate_id": estimate_id,
                "max_units": 8,
            },
            idempotency_key="draft-accuracy-fixture",
        )
        client.v2_get_runs_run_id(run_id, brand_id=brand_id)
    quote, start, poll = requests
    assert quote.url.path == "/v2/runs"
    quote_body = json.loads(quote.content)
    assert quote_body["estimate"] is True
    assert quote_body["draft_revision"] == 2
    assert "idempotency-key" not in quote.headers
    assert start.url.path == "/v2/runs"
    assert start.headers["idempotency-key"] == "draft-accuracy-fixture"
    assert poll.url.path == f"/v2/runs/{run_id}"
    assert poll.url.params["brand_id"] == brand_id


def test_v2_sdk_reads_qualified_estimates_and_cancels_with_a_query_reason() -> None:
    requests: list[httpx.Request] = []

    def handle(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(202 if request.method == "DELETE" else 200, json={"data": {}})

    estimate = "estimate:" + "a" * 64
    run = "job:00000000-0000-4000-8000-000000000003"
    with aeo_sdk.AeoClient(KEY, base_url=BASE, transport=httpx.MockTransport(handle)) as client:
        client.v2_get_runs_run_id(estimate)
        client.v2_delete_runs_run_id(
            run, reason="Stopped by operator", idempotency_key="cancel-key"
        )
    quoted, cancelled = requests
    assert (quoted.method, quoted.url.path) == ("GET", f"/v2/runs/{estimate}")
    assert (cancelled.method, cancelled.url.path) == ("DELETE", f"/v2/runs/{run}")
    assert cancelled.url.params["reason"] == "Stopped by operator"
    assert cancelled.headers["idempotency-key"] == "cancel-key"
    assert cancelled.content == b""
