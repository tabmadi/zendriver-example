"""Tests for the request filter of the collector."""

import asyncio
from types import SimpleNamespace
from typing import Any

from main import on_request, pending_request_ids


def request_event(request_id: str, accept: str) -> Any:  # noqa: ANN401 the fake stands in for a CDP event
    """Build a fake `RequestWillBeSent` event with one Accept header."""
    return SimpleNamespace(request_id=request_id, request=SimpleNamespace(headers={"accept": accept}))


def test_tracks_only_json_requests() -> None:
    """A JSON request is tracked. An HTML request is not."""
    pending_request_ids.clear()

    asyncio.run(on_request(request_event("json-1", "application/json"), None))  # pyrefly: ignore[bad-argument-type]
    asyncio.run(on_request(request_event("html-1", "text/html"), None))  # pyrefly: ignore[bad-argument-type]

    assert "json-1" in pending_request_ids
    assert "html-1" not in pending_request_ids
