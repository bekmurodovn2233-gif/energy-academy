"""Opaque-box assertion and extraction helpers for E2E tests.

Strictly isolated from application internals: uses only stdlib and httpx.
"""

from __future__ import annotations

import math
from typing import Any

import httpx

_RESULT_CONTAINERS = (
    "result",
    "results",
    "outputs",
    "output",
    "summary",
    "metrics",
    "economics",
    "performance",
    "data",
    "envelope",
    "calculation",
    "validation",
)


def assert_json_response(
    resp: httpx.Response,
    expected_statuses: tuple[int, ...] = (200,),
) -> Any:
    """Assert HTTP status code is in expected_statuses and parse JSON body."""
    assert resp.status_code in expected_statuses, (
        f"Expected HTTP {expected_statuses} for {resp.request.method} {resp.request.url}, "
        f"got {resp.status_code}: {resp.text[:600]}"
    )
    return resp.json()


def assert_pagination_envelope(payload: Any) -> list[Any]:
    """Validate the PROJECT.md pagination contract: {items, total, limit, offset}."""
    assert isinstance(payload, dict), f"Expected pagination dict, got {type(payload).__name__}"
    for key in ("items", "total", "limit", "offset"):
        assert key in payload, f"Pagination envelope missing required key '{key}': {list(payload.keys())}"
    assert isinstance(payload["items"], list), "'items' must be a list"
    assert isinstance(payload["total"], int) and not isinstance(payload["total"], bool), "'total' must be int"
    assert isinstance(payload["limit"], int) and not isinstance(payload["limit"], bool), "'limit' must be int"
    assert isinstance(payload["offset"], int) and not isinstance(payload["offset"], bool), "'offset' must be int"
    assert payload["total"] >= 0, f"'total' must be >= 0, got {payload['total']}"
    assert payload["limit"] > 0, f"'limit' must be > 0, got {payload['limit']}"
    assert payload["offset"] >= 0, f"'offset' must be >= 0, got {payload['offset']}"
    assert len(payload["items"]) <= payload["limit"], (
        f"len(items)={len(payload['items'])} exceeds limit={payload['limit']}"
    )
    return payload["items"]


def extract_id(
    payload: dict[str, Any],
    keys: tuple[str, ...] = (
        "id",
        "job_id",
        "session_id",
        "conversation_id",
        "document_id",
        "calculation_id",
        "translation_id",
        "approval_id",
    ),
) -> str:
    """Extract a non-empty resource identifier from a JSON object."""
    assert isinstance(payload, dict), f"Expected dict for ID extraction, got {type(payload).__name__}"
    for key in keys:
        val = payload.get(key)
        if val is not None and str(val).strip():
            return str(val).strip()
    for container in ("data", "item", "job", "session", "conversation", "document", "user"):
        nested = payload.get(container)
        if isinstance(nested, dict):
            for key in keys:
                val = nested.get(key)
                if val is not None and str(val).strip():
                    return str(val).strip()
    raise AssertionError(f"Could not find non-empty ID in keys {keys} from payload keys {list(payload.keys())}")


def _is_real_number(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool) and math.isfinite(float(val))


def find_numeric(payload: Any, candidate_keys: tuple[str, ...]) -> float | None:
    """Recursively locate the first finite numeric value matching candidate_keys."""
    if not isinstance(payload, dict):
        return None
    for key in candidate_keys:
        val = payload.get(key)
        if _is_real_number(val):
            return float(val)
    for container in _RESULT_CONTAINERS:
        nested = payload.get(container)
        if isinstance(nested, dict):
            found = find_numeric(nested, candidate_keys)
            if found is not None:
                return found
    return None


def assert_positive_number(
    payload: dict[str, Any],
    candidate_keys: tuple[str, ...],
    label: str,
) -> float:
    """Assert that a numeric engineering output exists, is finite, and > 0."""
    val = find_numeric(payload, candidate_keys)
    assert val is not None, (
        f"Missing numeric metric '{label}' (checked keys {candidate_keys}) in payload: {payload}"
    )
    assert val > 0.0, f"Expected '{label}' > 0, got {val}"
    return val


def assert_bounded_number(
    payload: dict[str, Any],
    candidate_keys: tuple[str, ...],
    low: float,
    high: float,
    label: str,
) -> float:
    """Assert that a numeric engineering output exists and lies within [low, high]."""
    val = find_numeric(payload, candidate_keys)
    assert val is not None, (
        f"Missing numeric metric '{label}' (checked keys {candidate_keys}) in payload: {payload}"
    )
    assert low <= val <= high, f"Expected '{label}' in [{low}, {high}], got {val}"
    return val


def assert_non_empty_text(
    payload: dict[str, Any],
    candidate_keys: tuple[str, ...],
    label: str,
) -> str:
    """Assert at least one candidate key contains a non-empty string."""
    assert isinstance(payload, dict), f"Expected dict for '{label}', got {type(payload).__name__}"
    for key in candidate_keys:
        val = payload.get(key)
        if isinstance(val, str) and val.strip():
            return val.strip()
    for container in _RESULT_CONTAINERS:
        nested = payload.get(container)
        if isinstance(nested, dict):
            for key in candidate_keys:
                val = nested.get(key)
                if isinstance(val, str) and val.strip():
                    return val.strip()
    raise AssertionError(
        f"Missing non-empty text for '{label}' (checked keys {candidate_keys}) in payload keys {list(payload.keys())}"
    )


def extract_list(
    payload: Any,
    list_keys: tuple[str, ...] = (
        "items",
        "results",
        "sources",
        "citations",
        "documents",
        "regions",
        "lessons",
        "messages",
        "chunks",
        "approvals",
        "logs",
        "translations",
        "courses",
        "ecm_results",
        "ecms",
        "measures",
    ),
) -> list[Any]:
    """Extract a list from either a raw JSON array or an envelope dictionary."""
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in list_keys:
            val = payload.get(key)
            if isinstance(val, list):
                return val
        for container in _RESULT_CONTAINERS:
            nested = payload.get(container)
            if isinstance(nested, dict):
                for key in list_keys:
                    val = nested.get(key)
                    if isinstance(val, list):
                        return val
    raise AssertionError(f"Could not extract list from payload of type {type(payload).__name__}: {payload}")


def assert_admin_overview_shape(payload: Any) -> dict[str, Any]:
    """Validate Founder /api/v1/admin/overview analytics response shape."""
    assert isinstance(payload, dict), f"Expected dict for admin overview, got {type(payload).__name__}"
    for key in ("total_users", "online_15m", "active_24h", "active_7d", "inactive_7d"):
        assert key in payload, f"Admin overview missing required metric '{key}': {list(payload.keys())}"
        assert isinstance(payload[key], int) and payload[key] >= 0, (
            f"Admin overview metric '{key}' must be non-negative int, got {payload[key]!r}"
        )
    return payload
