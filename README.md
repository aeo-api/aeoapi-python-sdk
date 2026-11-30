<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/aeoapi-mark-on-dark.svg">
    <img src="assets/aeoapi-mark.svg" alt="AEO API" width="104" height="104">
  </picture>
</p>

<h1 align="center">AEO API Python SDK</h1>

<p align="center">
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/SDK-0.3.0-2C6BE0" alt="SDK version 0.3.0" /></a>
  <a href="https://aeoapi.dev/docs/sdks"><img src="https://img.shields.io/badge/API-v2-5BB0FF" alt="AEO API v2" /></a>
  <a href="#installation"><img src="https://img.shields.io/badge/python-3.10%2B-2C6BE0" alt="Python 3.10+" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT license" /></a>
  <a href="https://aeoapi.dev"><img src="https://img.shields.io/badge/Visit-aeoapi.dev-2C6BE0" alt="Website" /></a>
</p>

The Python SDK for [AEO API](https://aeoapi.dev) lets you track which brands appear in AI search answers and which pages those answers cite.

For the quickstart, use a key with `account:read` for the account overview and `usage:read` for usage.

```python
import os

from aeo_sdk import AeoClient

with AeoClient(os.environ["AEO_API_KEY"], base_url="https://api.aeoapi.dev") as client:
    account = client.v2_get_account()
    print(account.data)
```

[API reference](https://aeoapi.dev/docs/api-reference) · [SDK guides](https://aeoapi.dev/docs/sdks)

## Contents

- [Installation](#installation)
- [Authentication](#authentication)
- [Quickstart](#quickstart)
- [Pagination](#pagination)
- [Brands](#brands)
- [Prompts](#prompts)
- [Runs](#runs)
- [Reports](#reports)
- [Analytics](#analytics)
- [Drafts](#drafts)
- [Recommendations](#recommendations)
- [Supporting APIs](#supporting-apis)
- [Workflow helpers](#workflow-helpers)
- [Method reference](#method-reference)
- [Error handling](#error-handling)
- [Configuration](#configuration)
- [Examples and development](#examples-and-development)
- [License](#license)

## Installation

Requires Python 3.10 or later. From this repository, install the client and its dependencies.

```bash
python -m pip install .
```

## Authentication

Use a scoped key from your Analyzer or Optimizer account. Store it in `AEO_API_KEY` on your server. Pass its value to the client, which sends `Authorization: Bearer <API key>` with each request. [Getting started](https://aeoapi.dev/docs/getting-started)

## Quickstart

The examples below use the open client inside the `with` block. A successful call to `GET /v2/account` returns HTTP 200 and your account overview. To read usage, use the same key with `usage:read`.

```python
print(client.v2_get_account(view="usage").data)
```

## Pagination

Use `iter_items` with a cursor-based method to read all pages. Listing brands requires `brands:read`. The helper carries your filters to each page.

```python
from aeo_sdk import iter_items

for brand in iter_items(client.v2_get_brands, limit=10):
    print(brand)
```

## Brands

Read a page of brands with `brands:read`. Use a returned brand ID wherever a later example takes `brand_id`.

```python
result = client.v2_get_brands(limit=10)
```

## Prompts

Read the prompt library with `prompts:read`.

```python
result = client.v2_get_prompts(view="library", limit=10)
```

## Runs

To read a collection job, use a key with `collections:read` and the full `job:` ID returned when it started. Other run types have their own read permissions.

```python
result = client.v2_get_runs_run_id(run_id)
```

## Reports

Read a monthly report for one brand with `analytics:read`.

```python
result = client.v2_get_reports(view="report", brand_id=brand_id, month="2026-10")
```

## Analytics

Read visibility measurements for a brand over a date range with `analytics:read`.

```python
result = client.v2_get_analytics_dataset(
    "visibility", brand_id=brand_id,
    start_at="2026-10-01T00:00:00Z", end_at="2026-11-01T00:00:00Z",
)
```

## Drafts

List a brand's content drafts with `optimizations:read` on the Optimizer plan.

```python
result = client.v2_get_brands_brand_id_drafts(brand_id)
```

## Recommendations

Read a brand's diagnosis and recommended actions with `recommendations:read`.

```python
result = client.v2_get_recommendations(view="diagnosis", brand_id=brand_id)
```

## Supporting APIs

Read account limits for your plan with `account:read`.

```python
result = client.v2_get_account(view="limits")
```

## Workflow helpers

Pass the collection `job:` ID to `wait_for_run` with `collections:read`. It polls until the run finishes or requires approval. For `saved_check:` and `analyst:` IDs, also pass `brand_id` and use `analytics:read`. Use `await_run` with the async client.

```python
from aeo_sdk import wait_for_run

run = wait_for_run(client, run_id)
print(run)
```

## Method reference

All 27 methods are available on `AeoClient`. The async client uses the same names. For fields and permissions, see the [v2 API reference](https://aeoapi.dev/docs/api-reference).

### Account methods

| Method | Request | Purpose |
| --- | --- | --- |
| `v2_get_account` | `GET /v2/account` | Read account settings, limits, sources, or usage. |
| `v2_patch_account` | `PATCH /v2/account` | Update account tracking fields. |

### Analytics methods

| Method | Request | Purpose |
| --- | --- | --- |
| `v2_get_analytics_dataset` | `GET /v2/analytics/{dataset}` | Read an analytics dataset. |

### Attribution methods

| Method | Request | Purpose |
| --- | --- | --- |
| `v2_post_attribution_events` | `POST /v2/attribution/events` | Ingest consented attribution events. |

### Brands methods

| Method | Request | Purpose |
| --- | --- | --- |
| `v2_get_brands` | `GET /v2/brands` | List brands or discover categories. |
| `v2_post_brands` | `POST /v2/brands` | Create a brand. |
| `v2_get_brands_brand_id` | `GET /v2/brands/{brand_id}` | Read brand settings or activity. |
| `v2_patch_brands_brand_id` | `PATCH /v2/brands/{brand_id}` | Update brand settings. |
| `v2_get_brands_brand_id_drafts` | `GET /v2/brands/{brand_id}/drafts` | List Drafts. |
| `v2_get_brands_brand_id_drafts_draft_id` | `GET /v2/brands/{brand_id}/drafts/{draft_id}` | Get Draft. |
| `v2_patch_brands_brand_id_drafts_draft_id` | `PATCH /v2/brands/{brand_id}/drafts/{draft_id}` | Update a draft or change its status. |
| `v2_put_brands_brand_id_drafts_draft_id` | `PUT /v2/brands/{brand_id}/drafts/{draft_id}` | Create Draft. |
| `v2_delete_brands_brand_id_evidence_kind_key` | `DELETE /v2/brands/{brand_id}/evidence/{kind}/{key}` | Remove saved brand evidence. |
| `v2_get_brands_brand_id_evidence_kind_key` | `GET /v2/brands/{brand_id}/evidence/{kind}/{key}` | Lookup Keywords. |
| `v2_put_brands_brand_id_evidence_kind_key` | `PUT /v2/brands/{brand_id}/evidence/{kind}/{key}` | Save brand evidence. |

### Passages methods

| Method | Request | Purpose |
| --- | --- | --- |
| `v2_post_passages_search` | `POST /v2/passages/search` | Search. |

### Prompts methods

| Method | Request | Purpose |
| --- | --- | --- |
| `v2_get_prompts` | `GET /v2/prompts` | Read prompts, prompt sets, or topics. |
| `v2_patch_prompts` | `PATCH /v2/prompts` | Update prompts, prompt sets, or topics. |
| `v2_post_prompts` | `POST /v2/prompts` | Create, import, or preview prompts. |

### Recommendations methods

| Method | Request | Purpose |
| --- | --- | --- |
| `v2_get_recommendations` | `GET /v2/recommendations` | Read recommendations and actions. |
| `v2_patch_recommendations` | `PATCH /v2/recommendations` | Update recommendations or act on a recommendation. |

### Reports methods

| Method | Request | Purpose |
| --- | --- | --- |
| `v2_get_reports` | `GET /v2/reports` | Read reports or compare report results. |
| `v2_patch_reports` | `PATCH /v2/reports` | Create or revoke a report share link. |

### Runs methods

| Method | Request | Purpose |
| --- | --- | --- |
| `v2_get_runs` | `GET /v2/runs` | List managed runs or saved checks. |
| `v2_post_runs` | `POST /v2/runs` | Start a workflow or get an estimate. |
| `v2_delete_runs_run_id` | `DELETE /v2/runs/{run_id}` | Cancel a run. |
| `v2_get_runs_run_id` | `GET /v2/runs/{run_id}` | Read a run or estimate. |

## Error handling

The account overview call uses `account:read`. Catch `AeoApiError` for an HTTP error. Its status and request ID help you identify the failed call. `AeoTransportError` means the request could not complete over the network.

```python
from aeo_sdk import AeoApiError

try:
    result = client.v2_get_account()
except AeoApiError as error:
    print(error.status, error.code, error.request_id)
    raise
```

## Configuration

Set `base_url` to `https://api.aeoapi.dev`. The SDK adds the version to each path. Safe requests can retry up to twice by default. Pass `retry=RetryPolicy(max_retries=0)` to turn retries off.

## Examples and development

The [examples](examples/) read your account and list brands. Run the unit tests with

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

## License

[MIT](LICENSE).
