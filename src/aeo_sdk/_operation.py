"""Static description of one launch operation (generated table entries)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class OperationSpec:
    operation_id: str
    method: str
    path: str
    path_params: tuple[str, ...]
    query_params: tuple[str, ...]
    required_query: tuple[str, ...]
    has_body: bool
    idempotency_key: bool
    if_match: bool
    paginated: bool
    success_statuses: tuple[int, ...]
    billable: bool
    optional_idempotency_key: bool = False
    optional_if_match: bool = False
