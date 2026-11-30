"""Generated file. Do not edit by hand."""

# ruff: noqa: E501, UP013, UP037, UP040, RUF100
# fmt: off
from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import datetime
from typing import TYPE_CHECKING, Any, Final, Literal, NamedTuple, TypeAlias

from typing_extensions import NotRequired, TypedDict

from aeo_sdk._operation import OperationSpec

if TYPE_CHECKING:
    from aeo_sdk._response import Response

OPERATIONS: Final[dict[str, OperationSpec]] = {
    'v2GetAccount': OperationSpec(
        operation_id='v2GetAccount', method='GET', path='/v2/account',
        path_params=(), query_params=('brand_id', 'cursor', 'include', 'limit', 'period_end', 'period_start', 'resource_kind', 'view'),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=True,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PatchAccount': OperationSpec(
        operation_id='v2PatchAccount', method='PATCH', path='/v2/account',
        path_params=(), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200,),
        billable=False,
    ),
    'v2GetAnalyticsDataset': OperationSpec(
        operation_id='v2GetAnalyticsDataset', method='GET', path='/v2/analytics/{dataset}',
        path_params=('dataset',), query_params=('after_url', 'ai_search', 'audience_id', 'brand_id', 'category_id', 'checks_as_of', 'city', 'cohort_version', 'compare_end', 'compare_end_at', 'compare_start', 'compare_start_at', 'country', 'cursor', 'device', 'dimension', 'end', 'end_at', 'engine', 'group_by', 'group_id', 'include_evidence', 'include_page_details', 'language', 'limit', 'location_id', 'metric_version', 'mode', 'model', 'month', 'observation_id', 'offset', 'opportunities', 'ownership', 'page_id', 'page_type', 'persona_id', 'platform', 'previous_month', 'product_id', 'prompt_id', 'prompt_version', 'property', 'provider', 'report_id', 'search_activity', 'section', 'service_id', 'social_platform', 'stage', 'start', 'start_at', 'status', 'theme', 'topic_id', 'traffic_limit', 'traffic_offset', 'url', 'view', 'website'),
        required_query=('brand_id',), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=True,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PostAttributionEvents': OperationSpec(
        operation_id='v2PostAttributionEvents', method='POST', path='/v2/attribution/events',
        path_params=(), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=True,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(202,),
        billable=False,
    ),
    'v2GetBrands': OperationSpec(
        operation_id='v2GetBrands', method='GET', path='/v2/brands',
        path_params=(), query_params=('category_id', 'country', 'cursor', 'id', 'include_archived', 'limit', 'q', 'view'),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=True,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PostBrands': OperationSpec(
        operation_id='v2PostBrands', method='POST', path='/v2/brands',
        path_params=(), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=True,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(201,),
        billable=False,
    ),
    'v2GetBrandsBrandId': OperationSpec(
        operation_id='v2GetBrandsBrandId', method='GET', path='/v2/brands/{brand_id}',
        path_params=('brand_id',), query_params=('after', 'audit_id', 'city', 'cursor', 'kind', 'limit', 'postal_code', 'property', 'provider', 'region', 'status', 'store_code', 'view', 'website'),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=True,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PatchBrandsBrandId': OperationSpec(
        operation_id='v2PatchBrandsBrandId', method='PATCH', path='/v2/brands/{brand_id}',
        path_params=('brand_id',), query_params=('website',),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=True,
        if_match=False,
        optional_if_match=True,
        paginated=False,
        success_statuses=(200, 202),
        billable=False,
    ),
    'v2GetBrandsBrandIdDrafts': OperationSpec(
        operation_id='v2GetBrandsBrandIdDrafts', method='GET', path='/v2/brands/{brand_id}/drafts',
        path_params=('brand_id',), query_params=('item_id', 'limit', 'offset', 'status'),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200,),
        billable=False,
    ),
    'v2GetBrandsBrandIdDraftsDraftId': OperationSpec(
        operation_id='v2GetBrandsBrandIdDraftsDraftId', method='GET', path='/v2/brands/{brand_id}/drafts/{draft_id}',
        path_params=('brand_id', 'draft_id'), query_params=('include_citation_benchmark',),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PutBrandsBrandIdDraftsDraftId': OperationSpec(
        operation_id='v2PutBrandsBrandIdDraftsDraftId', method='PUT', path='/v2/brands/{brand_id}/drafts/{draft_id}',
        path_params=('brand_id', 'draft_id'), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PatchBrandsBrandIdDraftsDraftId': OperationSpec(
        operation_id='v2PatchBrandsBrandIdDraftsDraftId', method='PATCH', path='/v2/brands/{brand_id}/drafts/{draft_id}',
        path_params=('brand_id', 'draft_id'), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200,),
        billable=False,
    ),
    'v2GetBrandsBrandIdEvidenceKindKey': OperationSpec(
        operation_id='v2GetBrandsBrandIdEvidenceKindKey', method='GET', path='/v2/brands/{brand_id}/evidence/{kind}/{key}',
        path_params=('brand_id', 'key', 'kind'), query_params=('country', 'keywords', 'language', 'source_revision'),
        required_query=('country', 'keywords', 'language'), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PutBrandsBrandIdEvidenceKindKey': OperationSpec(
        operation_id='v2PutBrandsBrandIdEvidenceKindKey', method='PUT', path='/v2/brands/{brand_id}/evidence/{kind}/{key}',
        path_params=('brand_id', 'key', 'kind'), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200,),
        billable=False,
    ),
    'v2DeleteBrandsBrandIdEvidenceKindKey': OperationSpec(
        operation_id='v2DeleteBrandsBrandIdEvidenceKindKey', method='DELETE', path='/v2/brands/{brand_id}/evidence/{kind}/{key}',
        path_params=('brand_id', 'key', 'kind'), query_params=('expected_revision', 'source_revision'),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200, 204),
        billable=False,
    ),
    'v2PostPassagesSearch': OperationSpec(
        operation_id='v2PostPassagesSearch', method='POST', path='/v2/passages/search',
        path_params=(), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200,),
        billable=False,
    ),
    'v2GetPrompts': OperationSpec(
        operation_id='v2GetPrompts', method='GET', path='/v2/prompts',
        path_params=(), query_params=('audience_id', 'brand_id', 'category_id', 'country', 'cursor', 'format', 'group_id', 'id', 'include_archived', 'intent', 'language', 'limit', 'mode', 'offset', 'product_id', 'prompt_id', 'q', 'query', 'scope', 'service_id', 'source', 'stage', 'status', 'tag', 'view', 'website'),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=True,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PostPrompts': OperationSpec(
        operation_id='v2PostPrompts', method='POST', path='/v2/prompts',
        path_params=(), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=True,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200, 201, 202),
        billable=False,
    ),
    'v2PatchPrompts': OperationSpec(
        operation_id='v2PatchPrompts', method='PATCH', path='/v2/prompts',
        path_params=(), query_params=('brand_id', 'website'),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=True,
        if_match=False,
        optional_if_match=True,
        paginated=False,
        success_statuses=(200, 202),
        billable=False,
    ),
    'v2GetRecommendations': OperationSpec(
        operation_id='v2GetRecommendations', method='GET', path='/v2/recommendations',
        path_params=(), query_params=('action_id', 'action_type', 'assignee', 'brand_id', 'channel', 'content_type', 'cursor', 'include_citation_benchmark', 'include_citation_projection', 'item_id', 'limit', 'location_id', 'month', 'offset', 'priority', 'prompt_id', 'report_id', 'status', 'type', 'view'),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=True,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PatchRecommendations': OperationSpec(
        operation_id='v2PatchRecommendations', method='PATCH', path='/v2/recommendations',
        path_params=(), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=True,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200, 201, 202),
        billable=False,
    ),
    'v2GetReports': OperationSpec(
        operation_id='v2GetReports', method='GET', path='/v2/reports',
        path_params=(), query_params=('action_id', 'ai_search', 'brand_id', 'engine', 'follow_up_action_id', 'from_month', 'month', 'prompt_id', 'report_id', 'to_month', 'topic_id', 'view'),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PatchReports': OperationSpec(
        operation_id='v2PatchReports', method='PATCH', path='/v2/reports',
        path_params=(), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=True,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(201, 204),
        billable=False,
    ),
    'v2GetRuns': OperationSpec(
        operation_id='v2GetRuns', method='GET', path='/v2/runs',
        path_params=(), query_params=('brand_id', 'cursor', 'limit', 'offset', 'view'),
        required_query=('brand_id',), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=True,
        success_statuses=(200,),
        billable=False,
    ),
    'v2PostRuns': OperationSpec(
        operation_id='v2PostRuns', method='POST', path='/v2/runs',
        path_params=(), query_params=(),
        required_query=(), has_body=True,
        idempotency_key=False,
        optional_idempotency_key=True,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(200, 202),
        billable=False,
    ),
    'v2GetRunsRunId': OperationSpec(
        operation_id='v2GetRunsRunId', method='GET', path='/v2/runs/{run_id}',
        path_params=('run_id',), query_params=('brand_id', 'cursor', 'include_answers', 'limit', 'offset', 'simulation_only'),
        required_query=(), has_body=False,
        idempotency_key=False,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=True,
        success_statuses=(200,),
        billable=False,
    ),
    'v2DeleteRunsRunId': OperationSpec(
        operation_id='v2DeleteRunsRunId', method='DELETE', path='/v2/runs/{run_id}',
        path_params=('run_id',), query_params=('reason',),
        required_query=(), has_body=False,
        idempotency_key=True,
        optional_idempotency_key=False,
        if_match=False,
        optional_if_match=False,
        paginated=False,
        success_statuses=(202,),
        billable=False,
    ),
}


class VariantSelector(NamedTuple):
    source: Literal['body', 'query', 'path', 'identity']
    name: str
    value: str | bool | None
    default: str | bool | None
    qualified: bool


class VariantRequirements(NamedTuple):
    selectors: tuple[VariantSelector, ...]
    required_query: tuple[str, ...]
    idempotency_key: bool | None
    if_match: bool | None
    hubspot_access_token: bool | None


VARIANT_REQUIREMENTS: Final[dict[str, tuple[VariantRequirements, ...]]] = {
    'v2GetAccount': (
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'overview', 'overview', False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'limits', 'overview', False),
            ),
            required_query=('view',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'sources', 'overview', False),
            ),
            required_query=('view',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'usage', 'overview', False),
            ),
            required_query=('view',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'fields', None, False),
                VariantSelector('query', 'resource_kind', 'citation', None, False),
            ),
            required_query=('brand_id', 'view', 'resource_kind'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'fields', None, False),
                VariantSelector('query', 'resource_kind', 'prompt', None, False),
            ),
            required_query=('brand_id', 'view', 'resource_kind'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'fields', None, False),
                VariantSelector('query', 'resource_kind', 'topic', None, False),
            ),
            required_query=('brand_id', 'view', 'resource_kind'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PatchAccount': (
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'citation_fields', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'prompt_fields', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'topic_fields', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetAnalyticsDataset': (
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'prompts', None, False),
            ),
            required_query=('brand_id', 'start_at', 'end_at'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'visibility', None, False),
            ),
            required_query=('brand_id', 'start_at', 'end_at'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'locations', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'radar', None, False),
            ),
            required_query=('brand_id', 'start_at', 'end_at'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'keywords', None, False),
            ),
            required_query=('brand_id', 'start_at', 'end_at'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'attribution', None, False),
            ),
            required_query=('brand_id', 'start_at', 'end_at'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'brand_perception', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'dashboard', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'url_impact', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'page_experience', None, False),
            ),
            required_query=('brand_id', 'url'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'bing_insights', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'search_performance', None, False),
            ),
            required_query=('brand_id', 'start', 'end'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'answer_accuracy', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'wrong_claims', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'accuracy_facts', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'citations', None, False),
                VariantSelector('query', 'section', None, None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'citation_growth', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'page_checks', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'citation_gaps', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'missing_brand', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'citations', None, False),
                VariantSelector('query', 'section', 'domains', None, False),
            ),
            required_query=('brand_id', 'section'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'citations', None, False),
                VariantSelector('query', 'section', 'urls', None, False),
            ),
            required_query=('brand_id', 'section'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'citations', None, False),
                VariantSelector('query', 'section', 'timeline', None, False),
            ),
            required_query=('brand_id', 'section'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'citations', None, False),
                VariantSelector('query', 'section', 'channels', None, False),
            ),
            required_query=('brand_id', 'section'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'citations', None, False),
                VariantSelector('query', 'section', 'prompts', None, False),
            ),
            required_query=('brand_id', 'section'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'dataset', 'citations', None, False),
                VariantSelector('query', 'section', 'social_timeline', None, False),
            ),
            required_query=('brand_id', 'section'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PostAttributionEvents': (
        VariantRequirements(
            selectors=(
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetBrands': (
        VariantRequirements(
            selectors=(
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PostBrands': (
        VariantRequirements(
            selectors=(
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetBrandsBrandId': (
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'profile', 'profile', False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'locations', 'profile', False),
            ),
            required_query=('view',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'voice', 'profile', False),
            ),
            required_query=('view',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'suggestions', 'profile', False),
            ),
            required_query=('view',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'connection', None, False),
                VariantSelector('query', 'provider', 'bing', None, False),
            ),
            required_query=('view', 'provider'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'connection', None, False),
                VariantSelector('query', 'provider', 'webhook', None, False),
            ),
            required_query=('view', 'provider'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'schedule', None, False),
                VariantSelector('query', 'kind', 'managed', None, False),
            ),
            required_query=('view', 'kind'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'schedule', None, False),
                VariantSelector('query', 'kind', 'cited_page_sweep', None, False),
            ),
            required_query=('view', 'kind'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'schedule', None, False),
                VariantSelector('query', 'kind', 'answer_accuracy', None, False),
            ),
            required_query=('view', 'kind'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'content_events', None, False),
            ),
            required_query=('view',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PatchBrandsBrandId': (
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'brand', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=True,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'competitor_suggestions', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'profile', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=True,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'voice', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'connection', None, False),
                VariantSelector('body', 'provider', 'hubspot', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=False,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'connection', None, False),
                VariantSelector('body', 'provider', 'webhook', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'connection', None, False),
                VariantSelector('body', 'provider', 'bing', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'schedule', None, False),
                VariantSelector('body', 'kind', 'collection', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'schedule', None, False),
                VariantSelector('body', 'kind', 'cited_page_sweep', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'schedule', None, False),
                VariantSelector('body', 'kind', 'managed', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'schedule', None, False),
                VariantSelector('body', 'kind', 'answer_accuracy', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetBrandsBrandIdDrafts': (
        VariantRequirements(
            selectors=(
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetBrandsBrandIdDraftsDraftId': (
        VariantRequirements(
            selectors=(
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PutBrandsBrandIdDraftsDraftId': (
        VariantRequirements(
            selectors=(
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PatchBrandsBrandIdDraftsDraftId': (
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', None, None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'submit', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'request_changes', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'approve', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'hand_off', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'claim_delivery', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'report_publication', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'report_failure', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'archive', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'claim_artifact', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'record_artifact', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'transition', 'pause_artifacts', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetBrandsBrandIdEvidenceKindKey': (
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'keyword_dataset', None, False),
            ),
            required_query=('country', 'language', 'keywords'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PutBrandsBrandIdEvidenceKindKey': (
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'citation_review', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'keyword_dataset', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'access_logs', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'impact_target', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'traffic', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'page_experience', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'google_import', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'passage_document', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'prepublish_draft', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'verified_facts', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'accuracy_facts', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'prepublish_prompts', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'prepublish_competitors', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'prepublish_capture', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'asset_document', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2DeleteBrandsBrandIdEvidenceKindKey': (
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'citation_review', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'keyword_dataset', None, False),
            ),
            required_query=('source_revision',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'impact_target', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'passage_document', None, False),
            ),
            required_query=('expected_revision',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'prepublish_snapshot', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'kind', 'asset_document', None, False),
            ),
            required_query=('expected_revision',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PostPassagesSearch': (
        VariantRequirements(
            selectors=(
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetPrompts': (
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'library', 'library', False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'coverage', 'library', False),
            ),
            required_query=('brand_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'export', 'library', False),
            ),
            required_query=('brand_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'suggestions', 'library', False),
            ),
            required_query=('brand_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'metadata', 'library', False),
            ),
            required_query=('brand_id', 'prompt_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'history', 'library', False),
            ),
            required_query=('prompt_id', 'brand_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'topic_suggestions', 'library', False),
            ),
            required_query=('brand_id', 'query', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'sets', None, False),
            ),
            required_query=('brand_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'topics', None, False),
            ),
            required_query=('brand_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PostPrompts': (
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'create', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'build', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'generate', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'import', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'preview', None, False),
                VariantSelector('body', 'source', 'local', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'preview', None, False),
                VariantSelector('body', 'source', 'hubspot', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=True,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'preview', None, False),
                VariantSelector('body', 'source', 'conversations', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PatchPrompts': (
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'update', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=True,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'archive', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=True,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'request_delete', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=True,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'batch', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'metadata', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=True,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'set', None, False),
            ),
            required_query=('brand_id',),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'topic', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'action', 'topic_delete', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetRecommendations': (
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'diagnosis', 'diagnosis', False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'board', 'diagnosis', False),
            ),
            required_query=('brand_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'action', None, False),
                VariantSelector('query', 'action_id', 'optimization', None, True),
            ),
            required_query=('view', 'action_id'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'action', None, False),
                VariantSelector('query', 'action_id', 'analyst_action', None, True),
            ),
            required_query=('brand_id', 'view', 'action_id'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PatchRecommendations': (
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'board', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'act', None, False),
                VariantSelector('body', 'workflow', 'optimization', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'act', None, False),
                VariantSelector('body', 'workflow', 'analyst_action', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'act', None, False),
                VariantSelector('body', 'workflow', 'editorial_preview', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'decide', None, False),
                VariantSelector('body', 'action_id', 'optimization', None, True),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'decide', None, False),
                VariantSelector('body', 'action_id', 'analyst_action', None, True),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetReports': (
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'action_outcome', 'report', False),
            ),
            required_query=('action_id', 'brand_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'report', 'report', False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'compare', 'report', False),
            ),
            required_query=('brand_id', 'from_month', 'to_month', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'rollup', 'report', False),
            ),
            required_query=('view',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PatchReports': (
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'share_link_create', None, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'section', 'share_link_revoke', None, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetRuns': (
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'managed', 'managed', False),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('query', 'view', 'saved_checks', 'managed', False),
            ),
            required_query=('brand_id', 'view'),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2PostRuns': (
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'collect', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'audit', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'collect', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'explain_visibility_change', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'editorial_generation', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'page_refresh', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'citation_check', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'managed', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'managed_batch', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'prepublish_review', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'retrieval_benchmark', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'retrieval_regression', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'asset_readability', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'query_fanout_coverage', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'verify_answer_claims', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'persona_geo_divergence', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'context_position_test', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'passage_overlap', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'comparison_evidence_gaps', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'cited_page_sweep', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'cited_page_labelling', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'ai_search_topics', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'check_answer_accuracy', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'check_draft_accuracy', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'brave_submit', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'retrieval_win_rate', None, False),
                VariantSelector('body', 'estimate', False, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'audit', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'prompt_suggestions', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'editorial_generation', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'managed_batch', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'managed', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'cited_page_sweep', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'cited_page_labelling', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'ai_search_topics', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'check_answer_accuracy', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'check_draft_accuracy', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'passage_overlap', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'prepublish_review', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'query_fanout_coverage', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'retrieval_benchmark', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'retrieval_regression', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'retrieval_win_rate', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('body', 'workflow', 'verify_answer_claims', None, False),
                VariantSelector('body', 'estimate', True, False, False),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2GetRunsRunId': (
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'audit', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'citation_check', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'job', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'analyst', None, True),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'editorial_generation', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'saved_check', None, True),
            ),
            required_query=('brand_id',),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'managed', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'prepublish_review', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'retrieval_benchmark', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'retrieval_regression', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'asset_readability', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'query_fanout_coverage', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'verify_answer_claims', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'persona_geo_divergence', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'context_position_test', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'passage_overlap', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'comparison_evidence_gaps', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'ai_search_topics', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'check_answer_accuracy', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'check_draft_accuracy', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'brave_submit', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'estimate', None, True),
            ),
            required_query=(),
            idempotency_key=None,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
    'v2DeleteRunsRunId': (
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'job', None, True),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'managed', None, True),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
        VariantRequirements(
            selectors=(
                VariantSelector('path', 'run_id', 'audit', None, True),
            ),
            required_query=(),
            idempotency_key=True,
            if_match=None,
            hubspot_access_token=None,
        ),
    ),
}

AssetOutputReadabilityManifest = TypedDict(
    "AssetOutputReadabilityManifest",
    {
        "evaluation_version": "Literal['asset-readability-r1']",
        "evidence_limit": "Literal[3]",
        "projection_version": "Literal['supplied-equivalent-r1']",
        "ranker_version": "Literal['readability-70172dbdc795d6471cb328f7']",
    },
)

ClaimSimulationEstimateRequest = TypedDict(
    "ClaimSimulationEstimateRequest",
    {
        "brand_id": "str",
        "observation_id": "str",
        "simulation_options": "SavedDiagnosticSimulationOptions",
        "workflow": "Literal['verify_answer_claims']",
    },
)

ClaimSimulationOutputAssertion = TypedDict(
    "ClaimSimulationOutputAssertion",
    {
        "as_of": "str",
        "kind": "Literal['money', 'date', 'quantity', 'qualitative']",
        "predicate": "str",
        "qualifier": "NotRequired[str | None]",
        "subject": "str",
        "value": "str",
    },
)

ClaimSimulationOutputCitation = TypedDict(
    "ClaimSimulationOutputCitation",
    {
        "excerpt": "NotRequired[str | None]",
        "fact_id": "str",
        "revision": "str",
    },
)

ClaimSimulationOutputClaimDeterministicCheck = TypedDict(
    "ClaimSimulationOutputClaimDeterministicCheck",
    {
        "evidence": "list[ClaimSimulationOutputCitation]",
        "reason": "Literal['matching_price', 'different_price', 'previous_price', 'no_current_fact', 'conflicting_facts', 'too_many_facts', 'market_not_supported']",
        "status": "Literal['supported', 'contradicted', 'outdated', 'insufficient_evidence']",
    },
)

ClaimSimulationOutputClaimWorkflowRow = TypedDict(
    "ClaimSimulationOutputClaimWorkflowRow",
    {
        "claim": "NotRequired[ClaimSimulationOutputAssertion | None]",
        "deterministic": "NotRequired[ClaimSimulationOutputClaimDeterministicCheck | None]",
        "end_offset": "NotRequired[int | None]",
        "id": "str",
        "judgment": "ClaimSimulationOutputJudgment",
        "start_offset": "NotRequired[int | None]",
    },
)

ClaimSimulationOutputJudgment = TypedDict(
    "ClaimSimulationOutputJudgment",
    {
        "evidence": "NotRequired[list[ClaimSimulationOutputCitation]]",
        "method_revision": "NotRequired[Literal['claim-review-r1']]",
        "status": "Literal['supported', 'contradicted', 'insufficient_evidence']",
    },
)

ClaimSimulationResult = TypedDict(
    "ClaimSimulationResult",
    {
        "answer_status": "Literal['claims_extracted', 'claim_limit_reached', 'no_supported_claim_format', 'complete_answer_missing']",
        "eligible_count": "int",
        "kind": "NotRequired[Literal['simulation']]",
        "method_revision": "NotRequired[Literal['claim-review-r1']]",
        "observation_id": "str",
        "rows": "list[ClaimSimulationOutputClaimWorkflowRow]",
        "status": "Literal['complete', 'insufficient_evidence']",
    },
)

ClaimSimulationStartRequest = TypedDict(
    "ClaimSimulationStartRequest",
    {
        "brand_id": "str",
        "estimate_id": "str",
        "max_units": "int",
        "observation_id": "str",
        "simulation_options": "SavedDiagnosticSimulationOptions",
        "workflow": "Literal['verify_answer_claims']",
    },
)

FanoutSimulationEstimateRequest = TypedDict(
    "FanoutSimulationEstimateRequest",
    {
        "brand_id": "str",
        "observation_id": "NotRequired[str | None]",
        "prompt_id": "str",
        "prompt_set_revision": "str",
        "simulation_options": "SavedDiagnosticSimulationOptions",
        "website": "NotRequired[str | None]",
        "workflow": "Literal['query_fanout_coverage']",
    },
)

FanoutSimulationOutputCoverageStatus: TypeAlias = "Literal['covered', 'partial', 'gap', 'insufficient_corpus']"

FanoutSimulationOutputFanoutResultRow = TypedDict(
    "FanoutSimulationOutputFanoutResultRow",
    {
        "best_match_passage_id": "str | None",
        "eligible_passages": "int",
        "kind": "NotRequired[Literal['simulation']]",
        "match_score": "float | None",
        "method_revision": "NotRequired[Literal[1]]",
        "placement": "NotRequired[FanoutSimulationOutputPlacement | None]",
        "placement_reason": "NotRequired[FanoutSimulationOutputPlacementReason | None]",
        "question": "FanoutSimulationOutputSubquestion",
        "row_id": "str",
        "status": "FanoutSimulationOutputCoverageStatus",
        "term_coverage": "FanoutSimulationOutputTermCoverage",
    },
)

FanoutSimulationOutputPlacement = TypedDict(
    "FanoutSimulationOutputPlacement",
    {
        "action": "Literal['add_answer', 'add_internal_link']",
        "heading_anchor": "str",
        "page_id": "str",
        "target": "NotRequired[FanoutSimulationOutputPlacementTarget | None]",
        "url": "str",
    },
)

FanoutSimulationOutputPlacementReason: TypeAlias = "Literal['no_eligible_heading', 'already_covered']"

FanoutSimulationOutputPlacementTarget = TypedDict(
    "FanoutSimulationOutputPlacementTarget",
    {
        "heading_anchor": "str",
        "page_id": "str",
        "url": "str",
    },
)

FanoutSimulationOutputSubquestion = TypedDict(
    "FanoutSimulationOutputSubquestion",
    {
        "event_ordinal": "NotRequired[int | None]",
        "focus_terms": "list[str]",
        "observation_id": "NotRequired[str | None]",
        "origin": "NotRequired[Literal['inferred', 'observed']]",
        "text": "str",
    },
)

FanoutSimulationOutputTermCoverage = TypedDict(
    "FanoutSimulationOutputTermCoverage",
    {
        "matched_terms": "list[str]",
        "missing_terms": "list[str]",
        "passage_ids": "list[str]",
        "status": "FanoutSimulationOutputCoverageStatus",
    },
)

FanoutSimulationResult = TypedDict(
    "FanoutSimulationResult",
    {
        "kind": "NotRequired[Literal['simulation']]",
        "method_revision": "NotRequired[Literal[1]]",
        "prompt_id": "str",
        "prompt_set_revision": "str",
        "prompt_version": "int",
        "rows": "list[FanoutSimulationOutputFanoutResultRow]",
        "status": "Literal['complete', 'insufficient_corpus']",
    },
)

FanoutSimulationStartRequest = TypedDict(
    "FanoutSimulationStartRequest",
    {
        "brand_id": "str",
        "estimate_id": "str",
        "max_units": "int",
        "observation_id": "NotRequired[str | None]",
        "prompt_id": "str",
        "prompt_set_revision": "str",
        "simulation_options": "SavedDiagnosticSimulationOptions",
        "website": "NotRequired[str | None]",
        "workflow": "Literal['query_fanout_coverage']",
    },
)

ManagedReportEvent = TypedDict(
    "ManagedReportEvent",
    {
        "brand_id": "str",
        "check_id": "str | None",
        "credits_charged": "int",
        "failure_reason": "Literal['access_restricted', 'limit_reached', 'input_missing', 'approval_expired', 'cancelled', 'check_failed', 'check_incomplete', None]",
        "hold_reasons": "list[Literal['retry_pending', 'under_review']]",
        "id": "str",
        "occurred_at": "str",
        "progress": "dict[str, Any]",
        "report_id": "str | None",
        "report_status": "Literal['pending', 'ready', 'not_available']",
        "run_id": "str",
        "status": "Literal['completed', 'partial', 'failed', 'cancelled', 'rejected', 'stale_approval']",
        "type": "Literal['aeo.report.completed', 'aeo.report.failed']",
    },
)

OverlapSimulationEstimateRequest = TypedDict(
    "OverlapSimulationEstimateRequest",
    {
        "brand_id": "str",
        "content_items": "list[OverlapSimulationInputContentMetadata]",
        "excerpts": "NotRequired[list[OverlapSimulationInputFocusedExcerpt]]",
        "match_threshold": "NotRequired[float]",
        "questions": "list[OverlapSimulationInputOverlapQuestion]",
        "simulation_options": "SavedDiagnosticSimulationOptions",
        "workflow": "Literal['passage_overlap']",
    },
)

OverlapSimulationInputContentMetadata = TypedDict(
    "OverlapSimulationInputContentMetadata",
    {
        "boilerplate": "NotRequired[bool]",
        "canonical_url": "NotRequired[str | None]",
        "content_id": "str",
        "language": "NotRequired[str]",
        "product_edition": "NotRequired[str]",
    },
)

OverlapSimulationInputFocusedExcerpt = TypedDict(
    "OverlapSimulationInputFocusedExcerpt",
    {
        "passage_id": "str",
        "text": "str",
    },
)

OverlapSimulationInputOverlapQuestion = TypedDict(
    "OverlapSimulationInputOverlapQuestion",
    {
        "focus_terms": "list[str]",
        "id": "str",
    },
)

OverlapSimulationOutputOverlapMergeRow = TypedDict(
    "OverlapSimulationOutputOverlapMergeRow",
    {
        "action": "NotRequired[Literal['merge']]",
        "group_id": "str",
        "passages": "list[OverlapSimulationOutputSourceSpan]",
        "question_id": "str",
        "row_id": "str",
    },
)

OverlapSimulationOutputOverlapTrimRow = TypedDict(
    "OverlapSimulationOutputOverlapTrimRow",
    {
        "action": "NotRequired[Literal['trim']]",
        "passage": "OverlapSimulationOutputSourceSpan",
        "question_id": "str",
        "row_id": "str",
        "trim_spans": "list[OverlapSimulationOutputSourceSpan]",
    },
)

OverlapSimulationOutputSourceSpan = TypedDict(
    "OverlapSimulationOutputSourceSpan",
    {
        "content_id": "str",
        "end_offset": "int",
        "excerpt": "NotRequired[str | None]",
        "excerpt_id": "str",
        "passage_id": "str",
        "source_revision": "str",
        "start_offset": "int",
        "url": "str",
    },
)

OverlapSimulationResult = TypedDict(
    "OverlapSimulationResult",
    {
        "eligible_passages": "int",
        "excluded_passages": "int",
        "measurement": "NotRequired[Literal['simulation']]",
        "method_revision": "NotRequired[Literal['passage-overlap-simulation-r1']]",
        "rows": "list[OverlapSimulationOutputOverlapMergeRow | OverlapSimulationOutputOverlapTrimRow]",
        "status": "Literal['complete', 'insufficient_evidence']",
        "trim_targets_checked": "int",
    },
)

OverlapSimulationStartRequest = TypedDict(
    "OverlapSimulationStartRequest",
    {
        "brand_id": "str",
        "content_items": "list[OverlapSimulationInputContentMetadata]",
        "estimate_id": "str",
        "excerpts": "NotRequired[list[OverlapSimulationInputFocusedExcerpt]]",
        "match_threshold": "NotRequired[float]",
        "max_units": "int",
        "questions": "list[OverlapSimulationInputOverlapQuestion]",
        "simulation_options": "SavedDiagnosticSimulationOptions",
        "workflow": "Literal['passage_overlap']",
    },
)

PatchBrandsBrandIdConnectionWebhookConsolidatedInput = TypedDict(
    "PatchBrandsBrandIdConnectionWebhookConsolidatedInput",
    {
        "event_types": "NotRequired[list[Literal['aeo.report.completed', 'aeo.report.failed']] | None]",
        "provider": "Literal['webhook']",
        "section": "Literal['connection']",
        "url": "str | None",
    },
)

PostRunsEstimatePassageOverlapConsolidatedInput = TypedDict(
    "PostRunsEstimatePassageOverlapConsolidatedInput",
    {
        "brand_id": "str",
        "content_items": "list[OverlapSimulationInputContentMetadata]",
        "estimate": "Literal[True]",
        "excerpts": "NotRequired[list[OverlapSimulationInputFocusedExcerpt]]",
        "match_threshold": "NotRequired[float]",
        "questions": "list[OverlapSimulationInputOverlapQuestion]",
        "simulation_options": "SavedDiagnosticSimulationOptions",
        "workflow": "Literal['passage_overlap']",
    },
)

PostRunsEstimatePrepublishReviewConsolidatedInput = TypedDict(
    "PostRunsEstimatePrepublishReviewConsolidatedInput",
    {
        "brand_id": "str",
        "captures": "NotRequired[PrepublishReviewSimulationCaptureReferences]",
        "competitor_corpus_revision": "NotRequired[str | None]",
        "draft_revision": "str",
        "estimate": "Literal[True]",
        "prompt_set_revision": "str",
        "simulation_options": "SavedRetrievalSimulationOptions",
        "top_k": "NotRequired[int]",
        "workflow": "Literal['prepublish_review']",
    },
)

PostRunsEstimateQueryFanoutCoverageConsolidatedInput = TypedDict(
    "PostRunsEstimateQueryFanoutCoverageConsolidatedInput",
    {
        "brand_id": "str",
        "estimate": "Literal[True]",
        "observation_id": "NotRequired[str | None]",
        "prompt_id": "str",
        "prompt_set_revision": "str",
        "simulation_options": "SavedDiagnosticSimulationOptions",
        "website": "NotRequired[str | None]",
        "workflow": "Literal['query_fanout_coverage']",
    },
)

PostRunsEstimateRetrievalBenchmarkConsolidatedInput = TypedDict(
    "PostRunsEstimateRetrievalBenchmarkConsolidatedInput",
    {
        "brand_id": "str",
        "competitor_corpus_revision": "NotRequired[str | None]",
        "draft_revision": "str",
        "estimate": "Literal[True]",
        "observed_citations": "NotRequired[list[RetrievalBenchmarkSimulationObservedCitation]]",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "SavedRetrievalSimulationOptions",
        "top_k": "NotRequired[int]",
        "workflow": "Literal['retrieval_benchmark']",
    },
)

PostRunsEstimateRetrievalRegressionConsolidatedInput = TypedDict(
    "PostRunsEstimateRetrievalRegressionConsolidatedInput",
    {
        "brand_id": "str",
        "estimate": "Literal[True]",
        "facts": "NotRequired[list[RetrievalRegressionSimulationRegressionFact]]",
        "policy": "NotRequired[RetrievalRegressionSimulationRegressionPolicy]",
        "production_index": "NotRequired[Literal['complete', 'partial']]",
        "production_revision": "str",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "SavedRetrievalSimulationOptions",
        "staging_index": "NotRequired[Literal['complete', 'partial']]",
        "staging_revision": "str",
        "top_k": "NotRequired[int]",
        "workflow": "Literal['retrieval_regression']",
    },
)

PostRunsEstimateRetrievalWinRateConsolidatedInput = TypedDict(
    "PostRunsEstimateRetrievalWinRateConsolidatedInput",
    {
        "brand_id": "str",
        "competitor_corpus_revision": "str",
        "draft_revision": "str",
        "estimate": "Literal[True]",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "NotRequired[RetrievalWinRateSimulationOptions]",
        "workflow": "Literal['retrieval_win_rate']",
    },
)

PostRunsEstimateVerifyAnswerClaimsConsolidatedInput = TypedDict(
    "PostRunsEstimateVerifyAnswerClaimsConsolidatedInput",
    {
        "brand_id": "str",
        "estimate": "Literal[True]",
        "observation_id": "str",
        "simulation_options": "SavedDiagnosticSimulationOptions",
        "workflow": "Literal['verify_answer_claims']",
    },
)

PostRunsRetrievalWinRateConsolidatedInput = TypedDict(
    "PostRunsRetrievalWinRateConsolidatedInput",
    {
        "brand_id": "str",
        "competitor_corpus_revision": "str",
        "draft_revision": "str",
        "estimate": "NotRequired[Literal[False]]",
        "estimate_id": "str",
        "max_units": "int",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "NotRequired[RetrievalWinRateSimulationOptions]",
        "workflow": "Literal['retrieval_win_rate']",
    },
)

PrepublishReviewSimulationCaptureReferences = TypedDict(
    "PrepublishReviewSimulationCaptureReferences",
    {
        "raw": "NotRequired[str | None]",
        "rendered": "NotRequired[str | None]",
    },
)

PrepublishReviewSimulationComparison: TypeAlias = "Literal['win', 'loss', 'tie', 'insufficient_evidence']"

PrepublishReviewSimulationEstimateRequest = TypedDict(
    "PrepublishReviewSimulationEstimateRequest",
    {
        "brand_id": "str",
        "captures": "NotRequired[PrepublishReviewSimulationCaptureReferences]",
        "competitor_corpus_revision": "NotRequired[str | None]",
        "draft_revision": "str",
        "prompt_set_revision": "str",
        "simulation_options": "SavedRetrievalSimulationOptions",
        "top_k": "NotRequired[int]",
        "workflow": "Literal['prepublish_review']",
    },
)

PrepublishReviewSimulationResult = TypedDict(
    "PrepublishReviewSimulationResult",
    {
        "candidate_count": "int",
        "eligible_comparisons": "int",
        "measurement": "Literal['simulation']",
        "method_revision": "str",
        "rows": "list[PrepublishReviewSimulationSimulationComparisonRow]",
        "status": "Literal['complete', 'insufficient_evidence']",
        "workflow": "Literal['prepublish_review']",
    },
)

PrepublishReviewSimulationSide: TypeAlias = "Literal['draft', 'competitor']"

PrepublishReviewSimulationSimulationCandidate = TypedDict(
    "PrepublishReviewSimulationSimulationCandidate",
    {
        "excerpt": "NotRequired[PrepublishReviewSimulationSimulationExcerpt]",
        "passage_id": "str",
        "rank": "int",
        "side": "PrepublishReviewSimulationSide",
    },
)

PrepublishReviewSimulationSimulationComparisonRow = TypedDict(
    "PrepublishReviewSimulationSimulationComparisonRow",
    {
        "candidates": "list[PrepublishReviewSimulationSimulationCandidate]",
        "outcome": "PrepublishReviewSimulationComparison",
        "prompt_id": "str",
        "subquery_id": "str",
    },
)

PrepublishReviewSimulationSimulationExcerpt = TypedDict(
    "PrepublishReviewSimulationSimulationExcerpt",
    {
        "end_offset": "int",
        "heading_path": "list[str]",
        "source_revision": "str",
        "start_offset": "int",
        "text": "str",
        "url": "str",
    },
)

PrepublishReviewSimulationStartRequest = TypedDict(
    "PrepublishReviewSimulationStartRequest",
    {
        "brand_id": "str",
        "captures": "NotRequired[PrepublishReviewSimulationCaptureReferences]",
        "competitor_corpus_revision": "NotRequired[str | None]",
        "draft_revision": "str",
        "estimate_id": "str",
        "max_units": "int",
        "prompt_set_revision": "str",
        "simulation_options": "SavedRetrievalSimulationOptions",
        "top_k": "NotRequired[int]",
        "workflow": "Literal['prepublish_review']",
    },
)

PromptGenerationOutcome = TypedDict(
    "PromptGenerationOutcome",
    {
        "reason": "Literal['no_eligible_candidates', 'web_evidence_missing']",
        "web_evidence_used": "bool",
    },
)

ReportWebhookConfiguration = TypedDict(
    "ReportWebhookConfiguration",
    {
        "event_types": "NotRequired[list[Literal['aeo.report.completed', 'aeo.report.failed']] | None]",
        "url": "str | None",
    },
)

ReportWebhookConfigured = TypedDict(
    "ReportWebhookConfigured",
    {
        "event_types": "list[Literal['aeo.report.completed', 'aeo.report.failed']]",
        "state": "Literal['configured']",
        "url": "str",
    },
)

ReportWebhookNotConfigured = TypedDict(
    "ReportWebhookNotConfigured",
    {
        "event_types": "list[Literal['aeo.report.completed', 'aeo.report.failed']]",
        "state": "Literal['not_configured']",
        "url": "None",
    },
)

ReportWebhookRegistered = TypedDict(
    "ReportWebhookRegistered",
    {
        "event_types": "list[Literal['aeo.report.completed', 'aeo.report.failed']]",
        "signing_secret": "str",
        "state": "Literal['configured']",
        "url": "str",
    },
)

RetrievalBenchmarkSimulationComparison: TypeAlias = "Literal['win', 'loss', 'tie', 'insufficient_evidence']"

RetrievalBenchmarkSimulationEstimateRequest = TypedDict(
    "RetrievalBenchmarkSimulationEstimateRequest",
    {
        "brand_id": "str",
        "competitor_corpus_revision": "NotRequired[str | None]",
        "draft_revision": "str",
        "observed_citations": "NotRequired[list[RetrievalBenchmarkSimulationObservedCitation]]",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "SavedRetrievalSimulationOptions",
        "top_k": "NotRequired[int]",
        "workflow": "Literal['retrieval_benchmark']",
    },
)

RetrievalBenchmarkSimulationObservedCitation = TypedDict(
    "RetrievalBenchmarkSimulationObservedCitation",
    {
        "observed_at": "str",
        "prompt_id": "str",
        "source_reference": "str",
        "url": "str",
    },
)

RetrievalBenchmarkSimulationResult = TypedDict(
    "RetrievalBenchmarkSimulationResult",
    {
        "candidate_count": "int",
        "eligible_comparisons": "int",
        "measurement": "Literal['simulation']",
        "method_revision": "str",
        "rows": "list[RetrievalBenchmarkSimulationSimulationComparisonRow]",
        "status": "Literal['complete', 'insufficient_evidence']",
        "workflow": "Literal['retrieval_benchmark']",
    },
)

RetrievalBenchmarkSimulationSide: TypeAlias = "Literal['draft', 'competitor']"

RetrievalBenchmarkSimulationSimulationCandidate = TypedDict(
    "RetrievalBenchmarkSimulationSimulationCandidate",
    {
        "excerpt": "NotRequired[RetrievalBenchmarkSimulationSimulationExcerpt]",
        "passage_id": "str",
        "rank": "int",
        "side": "RetrievalBenchmarkSimulationSide",
    },
)

RetrievalBenchmarkSimulationSimulationComparisonRow = TypedDict(
    "RetrievalBenchmarkSimulationSimulationComparisonRow",
    {
        "candidates": "list[RetrievalBenchmarkSimulationSimulationCandidate]",
        "outcome": "RetrievalBenchmarkSimulationComparison",
        "prompt_id": "str",
        "subquery_id": "str",
    },
)

RetrievalBenchmarkSimulationSimulationExcerpt = TypedDict(
    "RetrievalBenchmarkSimulationSimulationExcerpt",
    {
        "end_offset": "int",
        "heading_path": "list[str]",
        "source_revision": "str",
        "start_offset": "int",
        "text": "str",
        "url": "str",
    },
)

RetrievalBenchmarkSimulationStartRequest = TypedDict(
    "RetrievalBenchmarkSimulationStartRequest",
    {
        "brand_id": "str",
        "competitor_corpus_revision": "NotRequired[str | None]",
        "draft_revision": "str",
        "estimate_id": "str",
        "max_units": "int",
        "observed_citations": "NotRequired[list[RetrievalBenchmarkSimulationObservedCitation]]",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "SavedRetrievalSimulationOptions",
        "top_k": "NotRequired[int]",
        "workflow": "Literal['retrieval_benchmark']",
    },
)

RetrievalRegressionSimulationEstimateRequest = TypedDict(
    "RetrievalRegressionSimulationEstimateRequest",
    {
        "brand_id": "str",
        "facts": "NotRequired[list[RetrievalRegressionSimulationRegressionFact]]",
        "policy": "NotRequired[RetrievalRegressionSimulationRegressionPolicy]",
        "production_index": "NotRequired[Literal['complete', 'partial']]",
        "production_revision": "str",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "SavedRetrievalSimulationOptions",
        "staging_index": "NotRequired[Literal['complete', 'partial']]",
        "staging_revision": "str",
        "top_k": "NotRequired[int]",
        "workflow": "Literal['retrieval_regression']",
    },
)

RetrievalRegressionSimulationRegressionFact = TypedDict(
    "RetrievalRegressionSimulationRegressionFact",
    {
        "fact_id": "str",
        "phrase": "str",
        "prompt_id": "str",
    },
)

RetrievalRegressionSimulationRegressionPolicy = TypedDict(
    "RetrievalRegressionSimulationRegressionPolicy",
    {
        "critical_prompt_ids": "NotRequired[list[str]]",
        "max_coverage_drop": "NotRequired[float]",
        "max_lost_facts": "NotRequired[int]",
        "max_rank_drop": "NotRequired[int]",
        "mode": "NotRequired[Literal['warning', 'blocking']]",
        "on_pending": "NotRequired[Literal['inconclusive', 'fail']]",
    },
)

RetrievalRegressionSimulationResult = TypedDict(
    "RetrievalRegressionSimulationResult",
    {
        "evidence": "dict[str, Any]",
        "manifest": "dict[str, Any]",
        "method_revision": "str",
        "rows": "list[RetrievalRegressionSimulationRow]",
    },
)

RetrievalRegressionSimulationRow = TypedDict(
    "RetrievalRegressionSimulationRow",
    {
        "facts": "list[dict[str, Any]]",
        "prompt_id": "str",
        "reasons": "list[Literal['sample_missing', 'coverage_drop', 'rank_drop', 'lost_facts']]",
        "revision": "str",
        "subqueries": "list[dict[str, Any]]",
        "verdict": "Literal['pass', 'warn', 'fail', 'inconclusive']",
    },
)

RetrievalRegressionSimulationStartRequest = TypedDict(
    "RetrievalRegressionSimulationStartRequest",
    {
        "brand_id": "str",
        "estimate_id": "str",
        "facts": "NotRequired[list[RetrievalRegressionSimulationRegressionFact]]",
        "max_units": "int",
        "policy": "NotRequired[RetrievalRegressionSimulationRegressionPolicy]",
        "production_index": "NotRequired[Literal['complete', 'partial']]",
        "production_revision": "str",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "SavedRetrievalSimulationOptions",
        "staging_index": "NotRequired[Literal['complete', 'partial']]",
        "staging_revision": "str",
        "top_k": "NotRequired[int]",
        "workflow": "Literal['retrieval_regression']",
    },
)

RetrievalWinRateCount: TypeAlias = "int"

RetrievalWinRateDelivery: TypeAlias = "Literal['async', 'inline']"

RetrievalWinRateEstimateRequest = TypedDict(
    "RetrievalWinRateEstimateRequest",
    {
        "brand_id": "str",
        "competitor_corpus_revision": "str",
        "draft_revision": "str",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "NotRequired[RetrievalWinRateSimulationOptions]",
        "workflow": "Literal['retrieval_win_rate']",
    },
)

RetrievalWinRateExclusion: TypeAlias = "Literal['comparison_not_covered', 'paragraph_unranked', 'no_ranked_competitor']"

RetrievalWinRateInputKind: TypeAlias = "Literal['saved', 'text', 'url']"

RetrievalWinRateInsufficiency: TypeAlias = "Literal['no_eligible_trials', 'below_minimum_trials']"

RetrievalWinRateMode: TypeAlias = "Literal['persistent', 'ephemeral']"

RetrievalWinRateResult = TypedDict(
    "RetrievalWinRateResult",
    {
        "measurement": "Literal['simulation']",
        "method_revision": "Literal[1]",
        "minimum_eligible_trials": "Literal[3]",
        "rows": "list[RetrievalWinRateWinRateRow]",
        "status": "Literal['complete', 'insufficient_evidence']",
    },
)

RetrievalWinRateSimulationOptions = TypedDict(
    "RetrievalWinRateSimulationOptions",
    {
        "delivery": "NotRequired[RetrievalWinRateDelivery]",
        "input_kind": "NotRequired[RetrievalWinRateInputKind]",
        "max_candidates": "NotRequired[int]",
        "max_input_bytes": "NotRequired[int]",
        "max_input_tokens": "NotRequired[int]",
        "max_prompts": "NotRequired[int]",
        "mode": "RetrievalWinRateMode",
        "monitored_competitors": "NotRequired[None]",
        "revision_ids": "NotRequired[list[str]]",
    },
)

RetrievalWinRateStartRequest = TypedDict(
    "RetrievalWinRateStartRequest",
    {
        "brand_id": "str",
        "competitor_corpus_revision": "str",
        "draft_revision": "str",
        "estimate_id": "str",
        "max_units": "int",
        "prompt_ids": "list[str]",
        "prompt_set_revision": "str",
        "simulation_options": "NotRequired[RetrievalWinRateSimulationOptions]",
        "workflow": "Literal['retrieval_win_rate']",
    },
)

RetrievalWinRateWinRateRow = TypedDict(
    "RetrievalWinRateWinRateRow",
    {
        "eligible_trials": "RetrievalWinRateCount",
        "excluded_trials": "RetrievalWinRateCount",
        "exclusions": "dict[str, RetrievalWinRateCount]",
        "losses": "RetrievalWinRateCount",
        "paragraph_id": "str",
        "reason": "RetrievalWinRateInsufficiency | None",
        "status": "Literal['scored', 'insufficient_evidence']",
        "ties": "RetrievalWinRateCount",
        "win_rate": "float | None",
        "wins": "RetrievalWinRateCount",
    },
)

RunCitationProgress = TypedDict(
    "RunCitationProgress",
    {
        "citation_status": "NotRequired[Literal['in_progress', 'completed']]",
    },
)

SavedDiagnosticCaptureSelection = TypedDict(
    "SavedDiagnosticCaptureSelection",
    {
        "capture_revision_ids": "NotRequired[list[str]]",
        "limit": "NotRequired[int]",
        "observation_ids": "list[str]",
        "prompt_id": "str",
        "prompt_version": "int",
    },
)

SavedDiagnosticDelivery: TypeAlias = "Literal['async', 'inline']"

SavedDiagnosticInputKind: TypeAlias = "Literal['saved', 'text', 'url']"

SavedDiagnosticMode: TypeAlias = "Literal['persistent', 'ephemeral']"

SavedDiagnosticSimulationOptions = TypedDict(
    "SavedDiagnosticSimulationOptions",
    {
        "delivery": "NotRequired[SavedDiagnosticDelivery]",
        "input_kind": "NotRequired[SavedDiagnosticInputKind]",
        "max_candidates": "NotRequired[int]",
        "max_input_bytes": "NotRequired[int]",
        "max_input_tokens": "NotRequired[int]",
        "max_prompts": "NotRequired[int]",
        "mode": "SavedDiagnosticMode",
        "monitored_competitors": "NotRequired[SavedDiagnosticCaptureSelection | None]",
        "revision_ids": "NotRequired[list[str]]",
    },
)

SavedRetrievalCaptureSelection = TypedDict(
    "SavedRetrievalCaptureSelection",
    {
        "capture_revision_ids": "NotRequired[list[str]]",
        "limit": "NotRequired[int]",
        "observation_ids": "list[str]",
        "prompt_id": "str",
        "prompt_version": "int",
    },
)

SavedRetrievalDelivery: TypeAlias = "Literal['async', 'inline']"

SavedRetrievalInputKind: TypeAlias = "Literal['saved', 'text', 'url']"

SavedRetrievalMode: TypeAlias = "Literal['persistent', 'ephemeral']"

SavedRetrievalSimulationOptions = TypedDict(
    "SavedRetrievalSimulationOptions",
    {
        "delivery": "NotRequired[SavedRetrievalDelivery]",
        "input_kind": "NotRequired[SavedRetrievalInputKind]",
        "max_candidates": "NotRequired[int]",
        "max_input_bytes": "NotRequired[int]",
        "max_input_tokens": "NotRequired[int]",
        "max_prompts": "NotRequired[int]",
        "mode": "SavedRetrievalMode",
        "monitored_competitors": "NotRequired[SavedRetrievalCaptureSelection | None]",
        "revision_ids": "NotRequired[list[str]]",
    },
)


class V2SyncOperations:
    def _call(self, operation_id: str, **kwargs: Any) -> Response[Any]:
        raise NotImplementedError

    def v2_get_account(
        self,
        *,
        brand_id: str | None = None,
        cursor: str | None = None,
        include: Literal['overview', 'schedules', 'webhooks'] | None = None,
        limit: int | None = None,
        period_end: str | datetime | None = None,
        period_start: str | datetime | None = None,
        resource_kind: Literal['citation', 'prompt', 'topic'] | None = None,
        view: Literal['overview', 'limits', 'sources', 'usage', 'fields'] | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetAccount',
            path={},
            query={
                'brand_id': brand_id,
                'cursor': cursor,
                'include': include,
                'limit': limit,
                'period_end': period_end,
                'period_start': period_start,
                'resource_kind': resource_kind,
                'view': view,
            },
            body=None,
        )

    def v2_patch_account(
        self,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return self._call(
            'v2PatchAccount',
            path={},
            body=dict(body),
        )

    def v2_get_analytics_dataset(
        self,
        dataset: str,
        *,
        after_url: str | None = None,
        ai_search: str | None = None,
        audience_id: str | None = None,
        brand_id: str,
        category_id: str | None = None,
        checks_as_of: str | datetime | None = None,
        city: str | None = None,
        cohort_version: str | None = None,
        compare_end: str | None = None,
        compare_end_at: str | datetime | None = None,
        compare_start: str | None = None,
        compare_start_at: str | datetime | None = None,
        country: str | None = None,
        cursor: str | int | None = None,
        device: Literal['desktop', 'mobile', 'unknown'] | Literal['ALL', 'PHONE', 'DESKTOP', 'TABLET'] | None = None,
        dimension: Literal['date', 'query', 'page'] | None = None,
        end: str | None = None,
        end_at: str | datetime | None = None,
        engine: Literal['chatgpt', 'gemini', 'claude', 'perplexity', 'google', 'bing', 'brave', 'meta_ai', 'grok', 'universal'] | str | Literal['bing', 'google', 'split'] | None = None,
        group_by: Sequence[Literal['date', 'source', 'country', 'language', 'location', 'currency', 'city', 'region']] | Literal['location', 'city', 'region'] | Sequence[Literal['date', 'source', 'country', 'language', 'location', 'currency']] | Literal['platform', 'country', 'topic', 'persona', 'theme', 'location', 'city', 'region'] | None = None,
        group_id: str | None = None,
        include_evidence: bool | None = None,
        include_page_details: bool | None = None,
        language: str | None = None,
        limit: int | None = None,
        location_id: str | None = None,
        metric_version: str | None = None,
        mode: Literal['ui_normal', 'ui_search', 'api_normal', 'api_web', 'ai_mode', 'ai_overview', 'organic_search'] | None = None,
        model: Literal['same_session', 'last_observed_ai_30d', 'modeled_influence', 'ga4_reported'] | None = None,
        month: str | None = None,
        observation_id: str | None = None,
        offset: int | None = None,
        opportunities: bool | None = None,
        ownership: Literal['brand_owned', 'registered_competitor', 'other_external', 'unknown'] | None = None,
        page_id: str | None = None,
        page_type: Literal['blog', 'directory', 'review_site', 'news', 'forum', 'brand_site', 'competitor_site', 'marketplace', 'docs', 'social', 'press_release', 'comparison', 'roundup', 'guide', 'institution', 'reference', 'other', 'unknown', 'video'] | Literal['blog', 'directory', 'review_site', 'news', 'forum', 'brand_site', 'competitor_site', 'marketplace', 'docs', 'social', 'press_release', 'comparison', 'roundup', 'guide', 'institution', 'reference', 'other', 'unknown'] | None = None,
        persona_id: str | None = None,
        platform: Literal['chatgpt', 'gemini', 'claude', 'perplexity', 'google', 'bing', 'brave', 'meta_ai', 'grok', 'universal'] | str | None = None,
        previous_month: str | None = None,
        product_id: str | None = None,
        prompt_id: str | None = None,
        prompt_version: int | None = None,
        property: str | None = None,
        provider: str | None = None,
        report_id: str | None = None,
        search_activity: Literal['observed', 'not_observed', 'unknown'] | None = None,
        section: Literal['timeline', 'channels', 'prompts'] | Literal['domains'] | Literal['urls'] | Literal['timeline'] | Literal['channels'] | Literal['prompts'] | Literal['social_timeline'] | None = None,
        service_id: str | None = None,
        social_platform: Literal['linkedin', 'reddit', 'youtube'] | None = None,
        stage: Literal['awareness', 'consideration', 'evaluation', 'decision', 'retention'] | None = None,
        start: str | None = None,
        start_at: str | datetime | None = None,
        status: Literal['approved', 'needs_review', 'suggested'] | None = None,
        theme: Literal['pricing', 'features', 'availability', 'policy', 'company', 'integrations', 'other'] | None = None,
        topic_id: str | None = None,
        traffic_limit: int | None = None,
        traffic_offset: int | None = None,
        url: str | None = None,
        view: Literal['summary', 'history', 'compare'] | None = None,
        website: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetAnalyticsDataset',
            path={'dataset': dataset},
            query={
                'after_url': after_url,
                'ai_search': ai_search,
                'audience_id': audience_id,
                'brand_id': brand_id,
                'category_id': category_id,
                'checks_as_of': checks_as_of,
                'city': city,
                'cohort_version': cohort_version,
                'compare_end': compare_end,
                'compare_end_at': compare_end_at,
                'compare_start': compare_start,
                'compare_start_at': compare_start_at,
                'country': country,
                'cursor': cursor,
                'device': device,
                'dimension': dimension,
                'end': end,
                'end_at': end_at,
                'engine': engine,
                'group_by': group_by,
                'group_id': group_id,
                'include_evidence': include_evidence,
                'include_page_details': include_page_details,
                'language': language,
                'limit': limit,
                'location_id': location_id,
                'metric_version': metric_version,
                'mode': mode,
                'model': model,
                'month': month,
                'observation_id': observation_id,
                'offset': offset,
                'opportunities': opportunities,
                'ownership': ownership,
                'page_id': page_id,
                'page_type': page_type,
                'persona_id': persona_id,
                'platform': platform,
                'previous_month': previous_month,
                'product_id': product_id,
                'prompt_id': prompt_id,
                'prompt_version': prompt_version,
                'property': property,
                'provider': provider,
                'report_id': report_id,
                'search_activity': search_activity,
                'section': section,
                'service_id': service_id,
                'social_platform': social_platform,
                'stage': stage,
                'start': start,
                'start_at': start_at,
                'status': status,
                'theme': theme,
                'topic_id': topic_id,
                'traffic_limit': traffic_limit,
                'traffic_offset': traffic_offset,
                'url': url,
                'view': view,
                'website': website,
            },
            body=None,
        )

    def v2_post_attribution_events(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2PostAttributionEvents',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    def v2_get_brands(
        self,
        *,
        category_id: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        id: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        q: str | None = None,
        view: Literal['brands', 'categories'] | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetBrands',
            path={},
            query={
                'category_id': category_id,
                'country': country,
                'cursor': cursor,
                'id': id,
                'include_archived': include_archived,
                'limit': limit,
                'q': q,
                'view': view,
            },
            body=None,
        )

    def v2_post_brands(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2PostBrands',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    def v2_get_brands_brand_id(
        self,
        brand_id: str,
        *,
        after: int | None = None,
        audit_id: str | None = None,
        city: str | None = None,
        cursor: str | None = None,
        kind: Literal['managed', 'cited_page_sweep', 'answer_accuracy'] | None = None,
        limit: int | None = None,
        postal_code: str | None = None,
        property: str | None = None,
        provider: Literal['bing', 'webhook'] | None = None,
        region: str | None = None,
        status: Literal['active', 'paused', 'archived'] | None = None,
        store_code: str | None = None,
        view: Literal['profile', 'locations', 'voice', 'suggestions', 'connection', 'schedule', 'content_events'] | None = None,
        website: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetBrandsBrandId',
            path={'brand_id': brand_id},
            query={
                'after': after,
                'audit_id': audit_id,
                'city': city,
                'cursor': cursor,
                'kind': kind,
                'limit': limit,
                'postal_code': postal_code,
                'property': property,
                'provider': provider,
                'region': region,
                'status': status,
                'store_code': store_code,
                'view': view,
                'website': website,
            },
            body=None,
        )

    def v2_patch_brands_brand_id(
        self,
        brand_id: str,
        body: Mapping[str, Any],
        *,
        website: str | None = None,
        idempotency_key: str | None = None,
        if_match: str | int | None = None,
        hubspot_access_token: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2PatchBrandsBrandId',
            path={'brand_id': brand_id},
            query={
                'website': website,
            },
            body=dict(body),
            idempotency_key=idempotency_key,
            if_match=if_match,
            hubspot_access_token=hubspot_access_token,
        )

    def v2_get_brands_brand_id_drafts(
        self,
        brand_id: str,
        *,
        item_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        status: Literal['draft', 'in_review', 'changes_requested', 'approved', 'handed_off', 'publication_failed', 'published', 'archived', 'rolled_back'] | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetBrandsBrandIdDrafts',
            path={'brand_id': brand_id},
            query={
                'item_id': item_id,
                'limit': limit,
                'offset': offset,
                'status': status,
            },
            body=None,
        )

    def v2_get_brands_brand_id_drafts_draft_id(
        self,
        brand_id: str,
        draft_id: str,
        *,
        include_citation_benchmark: bool | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetBrandsBrandIdDraftsDraftId',
            path={'brand_id': brand_id, 'draft_id': draft_id},
            query={
                'include_citation_benchmark': include_citation_benchmark,
            },
            body=None,
        )

    def v2_put_brands_brand_id_drafts_draft_id(
        self,
        brand_id: str,
        draft_id: str,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return self._call(
            'v2PutBrandsBrandIdDraftsDraftId',
            path={'brand_id': brand_id, 'draft_id': draft_id},
            body=dict(body),
        )

    def v2_patch_brands_brand_id_drafts_draft_id(
        self,
        brand_id: str,
        draft_id: str,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return self._call(
            'v2PatchBrandsBrandIdDraftsDraftId',
            path={'brand_id': brand_id, 'draft_id': draft_id},
            body=dict(body),
        )

    def v2_get_brands_brand_id_evidence_kind_key(
        self,
        brand_id: str,
        key: str,
        kind: str,
        *,
        country: str,
        keywords: Sequence[str],
        language: str,
        source_revision: int | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetBrandsBrandIdEvidenceKindKey',
            path={'brand_id': brand_id, 'key': key, 'kind': kind},
            query={
                'country': country,
                'keywords': keywords,
                'language': language,
                'source_revision': source_revision,
            },
            body=None,
        )

    def v2_put_brands_brand_id_evidence_kind_key(
        self,
        brand_id: str,
        key: str,
        kind: str,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return self._call(
            'v2PutBrandsBrandIdEvidenceKindKey',
            path={'brand_id': brand_id, 'key': key, 'kind': kind},
            body=dict(body),
        )

    def v2_delete_brands_brand_id_evidence_kind_key(
        self,
        brand_id: str,
        key: str,
        kind: str,
        *,
        expected_revision: str | None = None,
        source_revision: int | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2DeleteBrandsBrandIdEvidenceKindKey',
            path={'brand_id': brand_id, 'key': key, 'kind': kind},
            query={
                'expected_revision': expected_revision,
                'source_revision': source_revision,
            },
            body=None,
        )

    def v2_post_passages_search(
        self,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return self._call(
            'v2PostPassagesSearch',
            path={},
            body=dict(body),
        )

    def v2_get_prompts(
        self,
        *,
        audience_id: str | None = None,
        brand_id: str | None = None,
        category_id: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        format: Literal['json', 'csv'] | None = None,
        group_id: str | None = None,
        id: str | None = None,
        include_archived: bool | None = None,
        intent: Literal['discovery', 'recommendation', 'evaluation', 'pricing', 'comparison', 'alternatives', 'use_case', 'transaction', 'local', 'troubleshooting', 'trust', 'informational'] | None = None,
        language: str | None = None,
        limit: int | None = None,
        mode: Literal['unbranded', 'branded', 'all'] | None = None,
        offset: int | None = None,
        product_id: str | None = None,
        prompt_id: str | None = None,
        q: str | None = None,
        query: str | None = None,
        scope: Literal['shared', 'private'] | None = None,
        service_id: str | None = None,
        source: Literal['all', 'crm', 'profile'] | None = None,
        stage: Literal['awareness', 'consideration', 'evaluation', 'decision', 'retention'] | None = None,
        status: Literal['active', 'archived'] | None = None,
        tag: str | None = None,
        view: Literal['library', 'coverage', 'export', 'suggestions', 'metadata', 'history', 'topic_suggestions', 'sets', 'topics'] | None = None,
        website: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetPrompts',
            path={},
            query={
                'audience_id': audience_id,
                'brand_id': brand_id,
                'category_id': category_id,
                'country': country,
                'cursor': cursor,
                'format': format,
                'group_id': group_id,
                'id': id,
                'include_archived': include_archived,
                'intent': intent,
                'language': language,
                'limit': limit,
                'mode': mode,
                'offset': offset,
                'product_id': product_id,
                'prompt_id': prompt_id,
                'q': q,
                'query': query,
                'scope': scope,
                'service_id': service_id,
                'source': source,
                'stage': stage,
                'status': status,
                'tag': tag,
                'view': view,
                'website': website,
            },
            body=None,
        )

    def v2_post_prompts(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
        hubspot_access_token: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2PostPrompts',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
            hubspot_access_token=hubspot_access_token,
        )

    def v2_patch_prompts(
        self,
        body: Mapping[str, Any],
        *,
        brand_id: str | None = None,
        website: str | None = None,
        idempotency_key: str | None = None,
        if_match: str | int | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2PatchPrompts',
            path={},
            query={
                'brand_id': brand_id,
                'website': website,
            },
            body=dict(body),
            idempotency_key=idempotency_key,
            if_match=if_match,
        )

    def v2_get_recommendations(
        self,
        *,
        action_id: str | None = None,
        action_type: Literal['create_content', 'update_content', 'outreach', 'fix_listing', 'update_robots', 'unblock_crawler', 'add_schema', 'fix_schema', 'fix_business_facts'] | None = None,
        assignee: str | None = None,
        brand_id: str | None = None,
        channel: Literal['site_audit', 'owned_content', 'social', 'outreach'] | None = None,
        content_type: str | None = None,
        cursor: str | None = None,
        include_citation_benchmark: bool | None = None,
        include_citation_projection: bool | None = None,
        item_id: str | None = None,
        limit: int | None = None,
        location_id: str | None = None,
        month: str | None = None,
        offset: int | None = None,
        priority: Literal['high', 'medium', 'low'] | None = None,
        prompt_id: str | None = None,
        report_id: str | None = None,
        status: Literal['open', 'resolved', 'dismissed'] | Literal['new', 'in_progress', 'completed', 'dismissed', 'archived', 'open', 'done'] | None = None,
        type: Literal['debugger', 'content', 'citation', 'technical', 'local'] | None = None,
        view: Literal['diagnosis', 'board', 'action'] | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetRecommendations',
            path={},
            query={
                'action_id': action_id,
                'action_type': action_type,
                'assignee': assignee,
                'brand_id': brand_id,
                'channel': channel,
                'content_type': content_type,
                'cursor': cursor,
                'include_citation_benchmark': include_citation_benchmark,
                'include_citation_projection': include_citation_projection,
                'item_id': item_id,
                'limit': limit,
                'location_id': location_id,
                'month': month,
                'offset': offset,
                'priority': priority,
                'prompt_id': prompt_id,
                'report_id': report_id,
                'status': status,
                'type': type,
                'view': view,
            },
            body=None,
        )

    def v2_patch_recommendations(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2PatchRecommendations',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    def v2_get_reports(
        self,
        *,
        action_id: str | None = None,
        ai_search: str | None = None,
        brand_id: str | None = None,
        engine: str | None = None,
        follow_up_action_id: str | None = None,
        from_month: str | None = None,
        month: str | None = None,
        prompt_id: str | None = None,
        report_id: str | None = None,
        to_month: str | None = None,
        topic_id: str | None = None,
        view: Literal['action_outcome', 'report', 'compare', 'rollup'] | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetReports',
            path={},
            query={
                'action_id': action_id,
                'ai_search': ai_search,
                'brand_id': brand_id,
                'engine': engine,
                'follow_up_action_id': follow_up_action_id,
                'from_month': from_month,
                'month': month,
                'prompt_id': prompt_id,
                'report_id': report_id,
                'to_month': to_month,
                'topic_id': topic_id,
                'view': view,
            },
            body=None,
        )

    def v2_patch_reports(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2PatchReports',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    def v2_get_runs(
        self,
        *,
        brand_id: str,
        cursor: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        view: Literal['managed', 'saved_checks'] | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetRuns',
            path={},
            query={
                'brand_id': brand_id,
                'cursor': cursor,
                'limit': limit,
                'offset': offset,
                'view': view,
            },
            body=None,
        )

    def v2_post_runs(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2PostRuns',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    def v2_get_runs_run_id(
        self,
        run_id: str,
        *,
        brand_id: str | None = None,
        cursor: str | None = None,
        include_answers: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        simulation_only: bool | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2GetRunsRunId',
            path={'run_id': run_id},
            query={
                'brand_id': brand_id,
                'cursor': cursor,
                'include_answers': include_answers,
                'limit': limit,
                'offset': offset,
                'simulation_only': simulation_only,
            },
            body=None,
        )

    def v2_delete_runs_run_id(
        self,
        run_id: str,
        *,
        reason: str | None = None,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return self._call(
            'v2DeleteRunsRunId',
            path={'run_id': run_id},
            query={
                'reason': reason,
            },
            body=None,
            idempotency_key=idempotency_key,
        )


class V2AsyncOperations:
    async def _call(self, operation_id: str, **kwargs: Any) -> Response[Any]:
        raise NotImplementedError

    async def v2_get_account(
        self,
        *,
        brand_id: str | None = None,
        cursor: str | None = None,
        include: Literal['overview', 'schedules', 'webhooks'] | None = None,
        limit: int | None = None,
        period_end: str | datetime | None = None,
        period_start: str | datetime | None = None,
        resource_kind: Literal['citation', 'prompt', 'topic'] | None = None,
        view: Literal['overview', 'limits', 'sources', 'usage', 'fields'] | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetAccount',
            path={},
            query={
                'brand_id': brand_id,
                'cursor': cursor,
                'include': include,
                'limit': limit,
                'period_end': period_end,
                'period_start': period_start,
                'resource_kind': resource_kind,
                'view': view,
            },
            body=None,
        )

    async def v2_patch_account(
        self,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return await self._call(
            'v2PatchAccount',
            path={},
            body=dict(body),
        )

    async def v2_get_analytics_dataset(
        self,
        dataset: str,
        *,
        after_url: str | None = None,
        ai_search: str | None = None,
        audience_id: str | None = None,
        brand_id: str,
        category_id: str | None = None,
        checks_as_of: str | datetime | None = None,
        city: str | None = None,
        cohort_version: str | None = None,
        compare_end: str | None = None,
        compare_end_at: str | datetime | None = None,
        compare_start: str | None = None,
        compare_start_at: str | datetime | None = None,
        country: str | None = None,
        cursor: str | int | None = None,
        device: Literal['desktop', 'mobile', 'unknown'] | Literal['ALL', 'PHONE', 'DESKTOP', 'TABLET'] | None = None,
        dimension: Literal['date', 'query', 'page'] | None = None,
        end: str | None = None,
        end_at: str | datetime | None = None,
        engine: Literal['chatgpt', 'gemini', 'claude', 'perplexity', 'google', 'bing', 'brave', 'meta_ai', 'grok', 'universal'] | str | Literal['bing', 'google', 'split'] | None = None,
        group_by: Sequence[Literal['date', 'source', 'country', 'language', 'location', 'currency', 'city', 'region']] | Literal['location', 'city', 'region'] | Sequence[Literal['date', 'source', 'country', 'language', 'location', 'currency']] | Literal['platform', 'country', 'topic', 'persona', 'theme', 'location', 'city', 'region'] | None = None,
        group_id: str | None = None,
        include_evidence: bool | None = None,
        include_page_details: bool | None = None,
        language: str | None = None,
        limit: int | None = None,
        location_id: str | None = None,
        metric_version: str | None = None,
        mode: Literal['ui_normal', 'ui_search', 'api_normal', 'api_web', 'ai_mode', 'ai_overview', 'organic_search'] | None = None,
        model: Literal['same_session', 'last_observed_ai_30d', 'modeled_influence', 'ga4_reported'] | None = None,
        month: str | None = None,
        observation_id: str | None = None,
        offset: int | None = None,
        opportunities: bool | None = None,
        ownership: Literal['brand_owned', 'registered_competitor', 'other_external', 'unknown'] | None = None,
        page_id: str | None = None,
        page_type: Literal['blog', 'directory', 'review_site', 'news', 'forum', 'brand_site', 'competitor_site', 'marketplace', 'docs', 'social', 'press_release', 'comparison', 'roundup', 'guide', 'institution', 'reference', 'other', 'unknown', 'video'] | Literal['blog', 'directory', 'review_site', 'news', 'forum', 'brand_site', 'competitor_site', 'marketplace', 'docs', 'social', 'press_release', 'comparison', 'roundup', 'guide', 'institution', 'reference', 'other', 'unknown'] | None = None,
        persona_id: str | None = None,
        platform: Literal['chatgpt', 'gemini', 'claude', 'perplexity', 'google', 'bing', 'brave', 'meta_ai', 'grok', 'universal'] | str | None = None,
        previous_month: str | None = None,
        product_id: str | None = None,
        prompt_id: str | None = None,
        prompt_version: int | None = None,
        property: str | None = None,
        provider: str | None = None,
        report_id: str | None = None,
        search_activity: Literal['observed', 'not_observed', 'unknown'] | None = None,
        section: Literal['timeline', 'channels', 'prompts'] | Literal['domains'] | Literal['urls'] | Literal['timeline'] | Literal['channels'] | Literal['prompts'] | Literal['social_timeline'] | None = None,
        service_id: str | None = None,
        social_platform: Literal['linkedin', 'reddit', 'youtube'] | None = None,
        stage: Literal['awareness', 'consideration', 'evaluation', 'decision', 'retention'] | None = None,
        start: str | None = None,
        start_at: str | datetime | None = None,
        status: Literal['approved', 'needs_review', 'suggested'] | None = None,
        theme: Literal['pricing', 'features', 'availability', 'policy', 'company', 'integrations', 'other'] | None = None,
        topic_id: str | None = None,
        traffic_limit: int | None = None,
        traffic_offset: int | None = None,
        url: str | None = None,
        view: Literal['summary', 'history', 'compare'] | None = None,
        website: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetAnalyticsDataset',
            path={'dataset': dataset},
            query={
                'after_url': after_url,
                'ai_search': ai_search,
                'audience_id': audience_id,
                'brand_id': brand_id,
                'category_id': category_id,
                'checks_as_of': checks_as_of,
                'city': city,
                'cohort_version': cohort_version,
                'compare_end': compare_end,
                'compare_end_at': compare_end_at,
                'compare_start': compare_start,
                'compare_start_at': compare_start_at,
                'country': country,
                'cursor': cursor,
                'device': device,
                'dimension': dimension,
                'end': end,
                'end_at': end_at,
                'engine': engine,
                'group_by': group_by,
                'group_id': group_id,
                'include_evidence': include_evidence,
                'include_page_details': include_page_details,
                'language': language,
                'limit': limit,
                'location_id': location_id,
                'metric_version': metric_version,
                'mode': mode,
                'model': model,
                'month': month,
                'observation_id': observation_id,
                'offset': offset,
                'opportunities': opportunities,
                'ownership': ownership,
                'page_id': page_id,
                'page_type': page_type,
                'persona_id': persona_id,
                'platform': platform,
                'previous_month': previous_month,
                'product_id': product_id,
                'prompt_id': prompt_id,
                'prompt_version': prompt_version,
                'property': property,
                'provider': provider,
                'report_id': report_id,
                'search_activity': search_activity,
                'section': section,
                'service_id': service_id,
                'social_platform': social_platform,
                'stage': stage,
                'start': start,
                'start_at': start_at,
                'status': status,
                'theme': theme,
                'topic_id': topic_id,
                'traffic_limit': traffic_limit,
                'traffic_offset': traffic_offset,
                'url': url,
                'view': view,
                'website': website,
            },
            body=None,
        )

    async def v2_post_attribution_events(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2PostAttributionEvents',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    async def v2_get_brands(
        self,
        *,
        category_id: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        id: str | None = None,
        include_archived: bool | None = None,
        limit: int | None = None,
        q: str | None = None,
        view: Literal['brands', 'categories'] | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetBrands',
            path={},
            query={
                'category_id': category_id,
                'country': country,
                'cursor': cursor,
                'id': id,
                'include_archived': include_archived,
                'limit': limit,
                'q': q,
                'view': view,
            },
            body=None,
        )

    async def v2_post_brands(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2PostBrands',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    async def v2_get_brands_brand_id(
        self,
        brand_id: str,
        *,
        after: int | None = None,
        audit_id: str | None = None,
        city: str | None = None,
        cursor: str | None = None,
        kind: Literal['managed', 'cited_page_sweep', 'answer_accuracy'] | None = None,
        limit: int | None = None,
        postal_code: str | None = None,
        property: str | None = None,
        provider: Literal['bing', 'webhook'] | None = None,
        region: str | None = None,
        status: Literal['active', 'paused', 'archived'] | None = None,
        store_code: str | None = None,
        view: Literal['profile', 'locations', 'voice', 'suggestions', 'connection', 'schedule', 'content_events'] | None = None,
        website: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetBrandsBrandId',
            path={'brand_id': brand_id},
            query={
                'after': after,
                'audit_id': audit_id,
                'city': city,
                'cursor': cursor,
                'kind': kind,
                'limit': limit,
                'postal_code': postal_code,
                'property': property,
                'provider': provider,
                'region': region,
                'status': status,
                'store_code': store_code,
                'view': view,
                'website': website,
            },
            body=None,
        )

    async def v2_patch_brands_brand_id(
        self,
        brand_id: str,
        body: Mapping[str, Any],
        *,
        website: str | None = None,
        idempotency_key: str | None = None,
        if_match: str | int | None = None,
        hubspot_access_token: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2PatchBrandsBrandId',
            path={'brand_id': brand_id},
            query={
                'website': website,
            },
            body=dict(body),
            idempotency_key=idempotency_key,
            if_match=if_match,
            hubspot_access_token=hubspot_access_token,
        )

    async def v2_get_brands_brand_id_drafts(
        self,
        brand_id: str,
        *,
        item_id: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        status: Literal['draft', 'in_review', 'changes_requested', 'approved', 'handed_off', 'publication_failed', 'published', 'archived', 'rolled_back'] | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetBrandsBrandIdDrafts',
            path={'brand_id': brand_id},
            query={
                'item_id': item_id,
                'limit': limit,
                'offset': offset,
                'status': status,
            },
            body=None,
        )

    async def v2_get_brands_brand_id_drafts_draft_id(
        self,
        brand_id: str,
        draft_id: str,
        *,
        include_citation_benchmark: bool | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetBrandsBrandIdDraftsDraftId',
            path={'brand_id': brand_id, 'draft_id': draft_id},
            query={
                'include_citation_benchmark': include_citation_benchmark,
            },
            body=None,
        )

    async def v2_put_brands_brand_id_drafts_draft_id(
        self,
        brand_id: str,
        draft_id: str,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return await self._call(
            'v2PutBrandsBrandIdDraftsDraftId',
            path={'brand_id': brand_id, 'draft_id': draft_id},
            body=dict(body),
        )

    async def v2_patch_brands_brand_id_drafts_draft_id(
        self,
        brand_id: str,
        draft_id: str,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return await self._call(
            'v2PatchBrandsBrandIdDraftsDraftId',
            path={'brand_id': brand_id, 'draft_id': draft_id},
            body=dict(body),
        )

    async def v2_get_brands_brand_id_evidence_kind_key(
        self,
        brand_id: str,
        key: str,
        kind: str,
        *,
        country: str,
        keywords: Sequence[str],
        language: str,
        source_revision: int | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetBrandsBrandIdEvidenceKindKey',
            path={'brand_id': brand_id, 'key': key, 'kind': kind},
            query={
                'country': country,
                'keywords': keywords,
                'language': language,
                'source_revision': source_revision,
            },
            body=None,
        )

    async def v2_put_brands_brand_id_evidence_kind_key(
        self,
        brand_id: str,
        key: str,
        kind: str,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return await self._call(
            'v2PutBrandsBrandIdEvidenceKindKey',
            path={'brand_id': brand_id, 'key': key, 'kind': kind},
            body=dict(body),
        )

    async def v2_delete_brands_brand_id_evidence_kind_key(
        self,
        brand_id: str,
        key: str,
        kind: str,
        *,
        expected_revision: str | None = None,
        source_revision: int | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2DeleteBrandsBrandIdEvidenceKindKey',
            path={'brand_id': brand_id, 'key': key, 'kind': kind},
            query={
                'expected_revision': expected_revision,
                'source_revision': source_revision,
            },
            body=None,
        )

    async def v2_post_passages_search(
        self,
        body: Mapping[str, Any],
    ) -> Response[Any]:
        return await self._call(
            'v2PostPassagesSearch',
            path={},
            body=dict(body),
        )

    async def v2_get_prompts(
        self,
        *,
        audience_id: str | None = None,
        brand_id: str | None = None,
        category_id: str | None = None,
        country: str | None = None,
        cursor: str | None = None,
        format: Literal['json', 'csv'] | None = None,
        group_id: str | None = None,
        id: str | None = None,
        include_archived: bool | None = None,
        intent: Literal['discovery', 'recommendation', 'evaluation', 'pricing', 'comparison', 'alternatives', 'use_case', 'transaction', 'local', 'troubleshooting', 'trust', 'informational'] | None = None,
        language: str | None = None,
        limit: int | None = None,
        mode: Literal['unbranded', 'branded', 'all'] | None = None,
        offset: int | None = None,
        product_id: str | None = None,
        prompt_id: str | None = None,
        q: str | None = None,
        query: str | None = None,
        scope: Literal['shared', 'private'] | None = None,
        service_id: str | None = None,
        source: Literal['all', 'crm', 'profile'] | None = None,
        stage: Literal['awareness', 'consideration', 'evaluation', 'decision', 'retention'] | None = None,
        status: Literal['active', 'archived'] | None = None,
        tag: str | None = None,
        view: Literal['library', 'coverage', 'export', 'suggestions', 'metadata', 'history', 'topic_suggestions', 'sets', 'topics'] | None = None,
        website: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetPrompts',
            path={},
            query={
                'audience_id': audience_id,
                'brand_id': brand_id,
                'category_id': category_id,
                'country': country,
                'cursor': cursor,
                'format': format,
                'group_id': group_id,
                'id': id,
                'include_archived': include_archived,
                'intent': intent,
                'language': language,
                'limit': limit,
                'mode': mode,
                'offset': offset,
                'product_id': product_id,
                'prompt_id': prompt_id,
                'q': q,
                'query': query,
                'scope': scope,
                'service_id': service_id,
                'source': source,
                'stage': stage,
                'status': status,
                'tag': tag,
                'view': view,
                'website': website,
            },
            body=None,
        )

    async def v2_post_prompts(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
        hubspot_access_token: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2PostPrompts',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
            hubspot_access_token=hubspot_access_token,
        )

    async def v2_patch_prompts(
        self,
        body: Mapping[str, Any],
        *,
        brand_id: str | None = None,
        website: str | None = None,
        idempotency_key: str | None = None,
        if_match: str | int | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2PatchPrompts',
            path={},
            query={
                'brand_id': brand_id,
                'website': website,
            },
            body=dict(body),
            idempotency_key=idempotency_key,
            if_match=if_match,
        )

    async def v2_get_recommendations(
        self,
        *,
        action_id: str | None = None,
        action_type: Literal['create_content', 'update_content', 'outreach', 'fix_listing', 'update_robots', 'unblock_crawler', 'add_schema', 'fix_schema', 'fix_business_facts'] | None = None,
        assignee: str | None = None,
        brand_id: str | None = None,
        channel: Literal['site_audit', 'owned_content', 'social', 'outreach'] | None = None,
        content_type: str | None = None,
        cursor: str | None = None,
        include_citation_benchmark: bool | None = None,
        include_citation_projection: bool | None = None,
        item_id: str | None = None,
        limit: int | None = None,
        location_id: str | None = None,
        month: str | None = None,
        offset: int | None = None,
        priority: Literal['high', 'medium', 'low'] | None = None,
        prompt_id: str | None = None,
        report_id: str | None = None,
        status: Literal['open', 'resolved', 'dismissed'] | Literal['new', 'in_progress', 'completed', 'dismissed', 'archived', 'open', 'done'] | None = None,
        type: Literal['debugger', 'content', 'citation', 'technical', 'local'] | None = None,
        view: Literal['diagnosis', 'board', 'action'] | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetRecommendations',
            path={},
            query={
                'action_id': action_id,
                'action_type': action_type,
                'assignee': assignee,
                'brand_id': brand_id,
                'channel': channel,
                'content_type': content_type,
                'cursor': cursor,
                'include_citation_benchmark': include_citation_benchmark,
                'include_citation_projection': include_citation_projection,
                'item_id': item_id,
                'limit': limit,
                'location_id': location_id,
                'month': month,
                'offset': offset,
                'priority': priority,
                'prompt_id': prompt_id,
                'report_id': report_id,
                'status': status,
                'type': type,
                'view': view,
            },
            body=None,
        )

    async def v2_patch_recommendations(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2PatchRecommendations',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    async def v2_get_reports(
        self,
        *,
        action_id: str | None = None,
        ai_search: str | None = None,
        brand_id: str | None = None,
        engine: str | None = None,
        follow_up_action_id: str | None = None,
        from_month: str | None = None,
        month: str | None = None,
        prompt_id: str | None = None,
        report_id: str | None = None,
        to_month: str | None = None,
        topic_id: str | None = None,
        view: Literal['action_outcome', 'report', 'compare', 'rollup'] | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetReports',
            path={},
            query={
                'action_id': action_id,
                'ai_search': ai_search,
                'brand_id': brand_id,
                'engine': engine,
                'follow_up_action_id': follow_up_action_id,
                'from_month': from_month,
                'month': month,
                'prompt_id': prompt_id,
                'report_id': report_id,
                'to_month': to_month,
                'topic_id': topic_id,
                'view': view,
            },
            body=None,
        )

    async def v2_patch_reports(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2PatchReports',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    async def v2_get_runs(
        self,
        *,
        brand_id: str,
        cursor: str | None = None,
        limit: int | None = None,
        offset: int | None = None,
        view: Literal['managed', 'saved_checks'] | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetRuns',
            path={},
            query={
                'brand_id': brand_id,
                'cursor': cursor,
                'limit': limit,
                'offset': offset,
                'view': view,
            },
            body=None,
        )

    async def v2_post_runs(
        self,
        body: Mapping[str, Any],
        *,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2PostRuns',
            path={},
            body=dict(body),
            idempotency_key=idempotency_key,
        )

    async def v2_get_runs_run_id(
        self,
        run_id: str,
        *,
        brand_id: str | None = None,
        cursor: str | None = None,
        include_answers: bool | None = None,
        limit: int | None = None,
        offset: int | None = None,
        simulation_only: bool | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2GetRunsRunId',
            path={'run_id': run_id},
            query={
                'brand_id': brand_id,
                'cursor': cursor,
                'include_answers': include_answers,
                'limit': limit,
                'offset': offset,
                'simulation_only': simulation_only,
            },
            body=None,
        )

    async def v2_delete_runs_run_id(
        self,
        run_id: str,
        *,
        reason: str | None = None,
        idempotency_key: str | None = None,
    ) -> Response[Any]:
        return await self._call(
            'v2DeleteRunsRunId',
            path={'run_id': run_id},
            query={
                'reason': reason,
            },
            body=None,
            idempotency_key=idempotency_key,
        )
