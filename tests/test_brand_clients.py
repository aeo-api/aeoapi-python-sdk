import json
from uuid import uuid4

import httpx
from aeo_sdk import AeoClient

from tests.support import BASE, KEY


def test_pause_sends_the_schedule_body_and_brand() -> None:
    brand = str(uuid4())

    def serve(request: httpx.Request) -> httpx.Response:
        assert request.method == "PATCH"
        assert request.url.path == f"/v2/brands/{brand}"
        assert request.headers["Idempotency-Key"] == "pause-001"
        assert json.loads(request.content) == {
            "section": "schedule",
            "kind": "managed",
            "enabled": False,
        }
        return httpx.Response(200, json={"data": {"enabled": False}, "meta": {}})

    with AeoClient(KEY, base_url=BASE, transport=httpx.MockTransport(serve)) as client:
        client.v2_patch_brands_brand_id(
            brand,
            {"section": "schedule", "kind": "managed", "enabled": False},
            idempotency_key="pause-001",
        )
