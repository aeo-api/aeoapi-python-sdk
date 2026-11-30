"""In-memory responses for SDK tests."""

import json
import re
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from uuid import uuid4

import httpx

BASE = "https://api.example.test"
KEY = uuid4().hex


@dataclass
class Example:
    method: str
    path: str
    status: int
    body: Any
    request: Any = None


def examples() -> dict[str, Example]:
    entries = json.loads(Path(__file__).with_name("examples.json").read_text())
    return {name: Example(**fields) for name, fields in entries.items()}


def _template(path: str) -> re.Pattern[str]:
    return re.compile("^" + re.sub(r"\{[^}]+\}", "[^/]+", path) + "$")


@dataclass
class SpecServer:
    """Serves example responses; records every request; optional scripted responses first."""

    requests: list[httpx.Request] = field(default_factory=list)
    script: list[Callable[[httpx.Request], httpx.Response]] = field(default_factory=list)

    def __post_init__(self) -> None:
        self._routes = [(e.method, _template(e.path), e) for e in examples().values()]

    def handle(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        if self.script:
            return self.script.pop(0)(request)
        for method, pattern, example in self._routes:
            raw = request.url.raw_path.split(b"?")[0].decode()
            if method == request.method and pattern.match(raw):
                return httpx.Response(
                    example.status, json=example.body, headers={"x-request-id": "r-1"}
                )
        return httpx.Response(
            404, json={"code": "not_found", "message": "m", "request_id": "r", "retryable": False}
        )

    def transport(self) -> httpx.MockTransport:
        return httpx.MockTransport(self.handle)


def error(
    status: int, code: str, retryable: bool, headers: Mapping[str, str] | None = None, **extra: Any
) -> Callable[[httpx.Request], httpx.Response]:
    body = {
        "code": code,
        "message": "illustrative",
        "request_id": "00000000-0000-4000-8000-000000000001",
        "retryable": retryable,
        **extra,
    }
    return lambda _request: httpx.Response(status, json=body, headers=dict(headers or {}))
