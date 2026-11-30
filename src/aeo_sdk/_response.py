"""A parsed API response with its body and headers."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from typing import Any, Generic, TypeVar

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class Response(Generic[T]):
    """A typed JSON response body or text export, with response headers."""

    status: int
    body: T
    headers: Mapping[str, str] = field(repr=False)

    @property
    def data(self) -> Any:
        return self.body["data"] if isinstance(self.body, Mapping) else None

    @property
    def meta(self) -> Mapping[str, Any]:
        meta = self.body.get("meta") if isinstance(self.body, Mapping) else None
        return meta if isinstance(meta, Mapping) else {}

    @property
    def next_cursor(self) -> str | None:
        cursor = self.meta.get("next_cursor") or self.headers.get("x-next-cursor")
        return cursor if isinstance(cursor, str) and cursor else None

    @property
    def warnings(self) -> list[str]:
        return [w for w in self.meta.get("warnings", []) if isinstance(w, str)]

    @property
    def request_id(self) -> str | None:
        return self.headers.get("x-request-id")

    @property
    def etag(self) -> str | None:
        return self.headers.get("etag")

    @property
    def usage_units(self) -> int | None:
        raw = self.headers.get("x-usage-units")
        return int(raw) if raw is not None and raw.isdigit() else None

    @property
    def location(self) -> str | None:
        return self.headers.get("location")
