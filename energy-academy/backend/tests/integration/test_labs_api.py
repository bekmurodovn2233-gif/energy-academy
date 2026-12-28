"""Integration tests for /api/v1/labs/sessions backed by real PostgreSQL eea_test."""

from __future__ import annotations

from uuid import uuid4

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_labs_requires_authentication(client: AsyncClient) -> None:
    """Unauthenticated requests to /api/v1/labs/sessions return 401."""
    res_list = await client.get("/api/v1/labs/sessions")
    assert res_list.status_code == 401

    res_create = await client.post(
        "/api/v1/labs/sessions",
        json={
            "lab_type": "thermal_turbine",
            "title": "Unauth test",
            "parameters": {"pressure_mpa": 13.0},
            "telemetry": {"power_mw": 150.0},
        },
    )
    assert res_create.status_code == 401


@pytest.mark.asyncio
async def test_labs_crud_all_three_types_and_filtering(
    client: AsyncClient,
    student_headers: dict[str, str],
) -> None:
    """Create, list, filter, retrieve, and delete sessions across all 3 locked lab_type values."""
    payloads = [
        {
            "lab_type": "thermal_turbine",
            "title": "Rankine 13 MPa run",
            "parameters": {"pressure_mpa": 13.0, "steam_temp_c": 540, "fuel_flow_kg_s": 12.5},
            "telemetry": {"rpm": 3000, "shaft_power_mw": 148.2, "thermal_efficiency_pct": 41.5},
        },
        {
            "lab_type": "solar_tracker",
            "title": "Tashkent Noon Tracker",
            "parameters": {"sun_hour": 12.0, "panel_tilt_deg": 35, "tracking_enabled": True},
            "telemetry": {"ac_power_kw": 48.6, "effective_irradiance": 960},
        },
        {
            "lab_type": "substation_110kv",
            "title": "Peak Load 95%",
            "parameters": {"load_factor_pct": 95, "cooling_fans": True, "breaker_closed": True},
            "metrics": {"apparent_power_mva": 38.0, "oil_temp_c": 78.4},
            "notes": "Peak Load 95%",
        },
    ]

    created_ids: list[str] = []
    for body in payloads:
        res = await client.post("/api/v1/labs/sessions", json=body, headers=student_headers)
        assert res.status_code == 201
        data = res.json()
        assert data["lab_type"] == body["lab_type"]
        assert data["title"] == body.get("title", body.get("notes"))
        assert data["parameters"] == body["parameters"]
        assert data["metrics"] == data["telemetry"]
        created_ids.append(data["id"])

    # List all sessions
    res_all = await client.get("/api/v1/labs/sessions", headers=student_headers)
    assert res_all.status_code == 200
    all_data = res_all.json()
    assert all_data["total"] == 3
    assert len(all_data["items"]) == 3
    assert all_data["limit"] == 20
    assert all_data["offset"] == 0

    # Pagination
    res_page = await client.get(
        "/api/v1/labs/sessions",
        params={"limit": 2, "offset": 1},
        headers=student_headers,
    )
    assert res_page.status_code == 200
    page_data = res_page.json()
    assert page_data["total"] == 3
    assert len(page_data["items"]) == 2
    assert page_data["limit"] == 2
    assert page_data["offset"] == 1

    # Filter by lab_type
    res_filtered = await client.get(
        "/api/v1/labs/sessions",
        params={"lab_type": "solar_tracker"},
        headers=student_headers,
    )
    assert res_filtered.status_code == 200
    filtered = res_filtered.json()
    assert filtered["total"] == 1
    assert filtered["items"][0]["lab_type"] == "solar_tracker"

    # Get by ID
    res_get = await client.get(
        f"/api/v1/labs/sessions/{created_ids[0]}",
        headers=student_headers,
    )
    assert res_get.status_code == 200
    assert res_get.json()["id"] == created_ids[0]

    # Delete by ID
    res_del = await client.delete(
        f"/api/v1/labs/sessions/{created_ids[0]}",
        headers=student_headers,
    )
    assert res_del.status_code == 204

    # Subsequent GET returns 404
    res_missing = await client.get(
        f"/api/v1/labs/sessions/{created_ids[0]}",
        headers=student_headers,
    )
    assert res_missing.status_code == 404


@pytest.mark.asyncio
async def test_labs_invalid_lab_type_returns_422(
    client: AsyncClient,
    student_headers: dict[str, str],
) -> None:
    """Invalid lab_type enum values are rejected with HTTP 422."""
    res = await client.post(
        "/api/v1/labs/sessions",
        json={
            "lab_type": "nuclear_reactor",
            "title": "Invalid",
            "parameters": {},
            "telemetry": {},
        },
        headers=student_headers,
    )
    assert res.status_code == 422


@pytest.mark.asyncio
async def test_labs_strict_user_scoping_prevents_idor(
    client: AsyncClient,
    student_headers: dict[str, str],
    engineer_headers: dict[str, str],
) -> None:
    """User B cannot list, read, or delete User A's 3D lab sessions."""
    res = await client.post(
        "/api/v1/labs/sessions",
        json={
            "lab_type": "thermal_turbine",
            "title": "Private Experiment",
            "parameters": {"pressure_mpa": 16.0},
            "telemetry": {"rpm": 3200},
        },
        headers=student_headers,
    )
    assert res.status_code == 201
    session_id = res.json()["id"]

    # Engineer sees 0 sessions
    res_list_b = await client.get("/api/v1/labs/sessions", headers=engineer_headers)
    assert res_list_b.status_code == 200
    assert res_list_b.json()["total"] == 0

    # Engineer GET -> 404
    res_get_b = await client.get(
        f"/api/v1/labs/sessions/{session_id}",
        headers=engineer_headers,
    )
    assert res_get_b.status_code == 404

    # Engineer DELETE -> 404
    res_del_b = await client.delete(
        f"/api/v1/labs/sessions/{session_id}",
        headers=engineer_headers,
    )
    assert res_del_b.status_code == 404

    # Random UUID DELETE -> 404
    res_del_missing = await client.delete(
        f"/api/v1/labs/sessions/{uuid4()}",
        headers=student_headers,
    )
    assert res_del_missing.status_code == 404


@pytest.mark.asyncio
async def test_labs_e2e_name_payload_without_telemetry(
    client: AsyncClient,
    student_headers: dict[str, str],
) -> None:
    """E2E payload with `name` and omitted `telemetry`/`metrics` persists cleanly."""
    res = await client.post(
        "/api/v1/labs/sessions",
        json={
            "lab_type": "thermal_turbine",
            "name": "Optimized 13 MPa / 540 C Turbine",
            "parameters": {"boilerPressureMpa": 13.0, "steamTempC": 540},
        },
        headers=student_headers,
    )
    assert res.status_code == 201
    data = res.json()
    assert data["name"] == "Optimized 13 MPa / 540 C Turbine"
    assert data["title"] == "Optimized 13 MPa / 540 C Turbine"
    assert data["notes"] == "Optimized 13 MPa / 540 C Turbine"
    assert data["metrics"] == {}
    assert data["telemetry"] == {}

