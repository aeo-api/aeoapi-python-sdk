"""Attribution events and reports through both Python clients."""

from __future__ import annotations

import asyncio
import json
from typing import Any

import aeo_sdk
import httpx

from tests.support import BASE, KEY, SpecServer

BRAND = "00000000-0000-4000-8000-0000000000bb"


def _event(**geo: Any) -> dict[str, Any]:
    return {"external_event_id": "evt-geo-1", "source": "shop", "brand_id": BRAND,
            "kind": "referral", "occurred_at": "2026-11-01T10:00:00Z", "session_id": "s-1",
            "consent_reference": "consent-ok", "referrer_url": "https://chatgpt.com/", **geo}  # fmt: skip


EVENTS = [
    _event(country="US", language="en-US"),
    {**_event(country=None, language=None), "external_event_id": "evt-geo-2"},
    {**_event(), "external_event_id": "evt-geo-3"},  # geography absent: stays absent
]
ROWS = [
    {"date": "2026-11-01", "country": "US", "language": "en-us",
     "source": "chatgpt", "referrals": 2},
    {"date": "2026-11-01", "country": None, "language": None,
     "source": "chatgpt", "referrals": 1},
]  # fmt: skip
RECEIPT = {"data": {"accepted": 3, "duplicates": 0, "rejected": [], "units": 0},
           "meta": {"request_id": "00000000-0000-4000-8000-000000000001",
                    "as_of": "2026-11-01T12:00:00Z"}}  # fmt: skip
ROWS_BODY = {"data": ROWS, "meta": {"request_id": "00000000-0000-4000-8000-000000000002",
                                    "as_of": "2026-11-01T12:00:00Z", "next_cursor": None}}  # fmt: skip


def _server() -> SpecServer:
    http = SpecServer()
    http.script = [lambda _r: httpx.Response(202, json=RECEIPT),
                   lambda _r: httpx.Response(200, json=ROWS_BODY)]  # fmt: skip
    return http


def _assert_no_extension_header(http: SpecServer) -> None:
    for request in http.requests:
        assert "x-aeo-extensions" not in {k.lower() for k in request.headers}


def test_python_sdk_sends_event_geography_and_returns_grouped_rows_unchanged() -> None:
    http = _server()
    client = aeo_sdk.AeoClient(KEY, base_url=BASE, transport=http.transport(), sleep=lambda s: None)
    client.v2_post_attribution_events({"events": EVENTS, "max_units": 5})
    rows = client.v2_get_analytics_dataset("attribution", brand_id=BRAND, start_at="2026-11-01T00:00:00Z",
                                  end_at="2026-11-02T00:00:00Z",
                                  group_by=["date", "country", "language"])  # fmt: skip
    post, get = http.requests
    assert json.loads(post.content)["events"] == EVENTS  # present, null and absent preserved
    assert get.url.params.get_list("group_by") == ["date", "country", "language"]
    assert rows.data == ROWS
    _assert_no_extension_header(http)


def test_async_python_sdk_matches() -> None:
    http = _server()

    async def run() -> Any:
        async with aeo_sdk.AsyncAeoClient(KEY, base_url=BASE, transport=http.transport(),
                                        sleep=lambda s: asyncio.sleep(0)) as client:  # fmt: skip
            await client.v2_post_attribution_events({"events": EVENTS, "max_units": 5})
            return await client.v2_get_analytics_dataset("attribution", brand_id=BRAND, start_at="2026-11-01T00:00:00Z",
                                                end_at="2026-11-02T00:00:00Z",
                                                group_by=["country"])  # fmt: skip

    rows = asyncio.run(run())
    assert json.loads(http.requests[0].content)["events"] == EVENTS
    assert rows.data == ROWS
    _assert_no_extension_header(http)
