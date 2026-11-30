"""SDK handling for both media types of the prompt export operation."""

from uuid import uuid4

import httpx
from aeo_sdk import AeoClient

from tests.support import BASE, KEY


def test_sdk_reads_csv_and_json_export_pages() -> None:
    brand_id = str(uuid4())

    def serve(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/v2/prompts"
        if request.url.params.get("format") == "csv":
            return httpx.Response(
                200,
                text="text\r\nWhat do appointments cost?\r\n",
                headers={"content-type": "text/csv; charset=utf-8", "x-next-cursor": "csv-next"},
            )
        return httpx.Response(
            200,
            json={
                "data": [{"text": "What do appointments cost?"}],
                "meta": {"next_cursor": "next"},
            },
        )

    with AeoClient(KEY, base_url=BASE, transport=httpx.MockTransport(serve)) as client:
        csv = client.v2_get_prompts(view="export", brand_id=brand_id, format="csv")
        assert csv.body == "text\r\nWhat do appointments cost?\r\n"
        assert csv.next_cursor == "csv-next"
        result = client.v2_get_prompts(view="export", brand_id=brand_id)
        assert result.data == [{"text": "What do appointments cost?"}]
        assert result.next_cursor == "next"


def test_sdk_sends_idempotent_profile_and_prompt_writes() -> None:
    import json

    brand_id = str(uuid4())
    headers_and_bodies = []

    def serve(request: httpx.Request) -> httpx.Response:
        headers_and_bodies.append(
            (
                request.method,
                request.url.path,
                request.headers["Idempotency-Key"],
                request.headers.get("If-Match"),
                json.loads(request.content),
            )
        )
        return httpx.Response(
            200 if request.method == "PATCH" else 201, json={"data": {}, "meta": {}}
        )

    with AeoClient(KEY, base_url=BASE, transport=httpx.MockTransport(serve)) as client:
        client.v2_patch_brands_brand_id(
            brand_id,
            {"section": "profile", "business_type": "b2b"},
            if_match=2,
            idempotency_key="profile-save-1",
        )
        client.v2_post_prompts(
            {
                "action": "import",
                "brand_id": brand_id,
                "format": "newline",
                "content": "How do I evaluate scheduling tools?",
            },
            idempotency_key="prompts-import-1",
        )
    assert headers_and_bodies == [
        (
            "PATCH",
            f"/v2/brands/{brand_id}",
            "profile-save-1",
            '"2"',
            {"section": "profile", "business_type": "b2b"},
        ),
        (
            "POST",
            "/v2/prompts",
            "prompts-import-1",
            None,
            {
                "action": "import",
                "brand_id": brand_id,
                "format": "newline",
                "content": "How do I evaluate scheduling tools?",
            },
        ),
    ]


def test_sdk_transmits_inbox_token_only_in_header() -> None:
    token = str(uuid4())

    def serve(request: httpx.Request) -> httpx.Response:
        assert request.headers["X-HubSpot-Access-Token"] == token
        assert request.headers["Authorization"] == f"Bearer {KEY}"
        assert token not in str(request.url)
        assert token.encode() not in request.content
        return httpx.Response(200, json={"data": {}, "meta": {}})

    with AeoClient(KEY, base_url=BASE, transport=httpx.MockTransport(serve)) as client:
        client.v2_patch_brands_brand_id(
            str(uuid4()),
            {"section": "connection", "provider": "hubspot", "state": "enabled", "inbox_id": "123"},
            hubspot_access_token=token,
        )
