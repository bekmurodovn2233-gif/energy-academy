"""Integration tests for all 4 calculator REST endpoints, validation bounds, history & IDOR."""

from uuid import uuid4

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_solar_regions_public_endpoint(client: AsyncClient) -> None:
    resp = await client.get("/api/v1/calculators/solar/regions")
    assert resp.status_code == 200
    regions = resp.json()["regions"]
    assert len(regions) == 5
    assert {r["code"] for r in regions} == {
        "tashkent",
        "samarkand",
        "bukhara",
        "nukus",
        "fergana",
    }


@pytest.mark.asyncio
async def test_all_four_calculators_anonymous_and_authenticated(
    client: AsyncClient,
    student_headers: dict[str, str],
) -> None:
    """All 4 calculators work anonymously (no save) and authenticated (with/without save)."""
    thermal_payload = {
        "steam_pressure_mpa": 13.0,
        "steam_temp_c": 540.0,
        "condenser_pressure_kpa": 5.0,
        "steam_mass_flow_kgs": 100.0,
        "turbine_efficiency": 0.86,
        "boiler_efficiency": 0.92,
        "generator_efficiency": 0.98,
        "fuel_lhv_mj_kg": 35.0,
        "save": True,
    }
    solar_payload = {
        "region": "tashkent",
        "daily_load_kwh": 50.0,
        "panel_watt_peak": 550.0,
        "performance_ratio": 0.78,
        "electricity_tariff_usd": 0.06,
        "capex_per_kwp_usd": 850.0,
        "save": True,
    }
    electrical_payload = {
        "active_power_kw": 1200.0,
        "voltage_kv": 10.0,
        "cos_phi": 0.80,
        "target_cos_phi": 0.95,
        "line_length_km": 3.0,
        "cable_material": "copper",
        "transformer_rated_kva": 2500.0,
        "save": True,
    }
    audit_payload = {
        "floor_area_m2": 5000.0,
        "indoor_temp_c": 20.0,
        "outdoor_temp_c": -8.0,
        "annual_energy_kwh": 950_000.0,
        "electricity_tariff_usd": 0.08,
        "ecms": [
            {
                "name": "LED Retrofit",
                "category": "led",
                "capex_usd": 25_000.0,
                "annual_savings_kwh": 120_000.0,
            },
            {
                "name": "VFD Drives",
                "category": "vfd",
                "capex_usd": 35_000.0,
                "annual_savings_kwh": 165_000.0,
            },
        ],
        "save": True,
    }

    # Anonymous calls return 200 with calculation_id=None
    for path, payload in (
        ("/api/v1/calculators/thermal", thermal_payload),
        ("/api/v1/calculators/solar", solar_payload),
        ("/api/v1/calculators/electrical", electrical_payload),
        ("/api/v1/calculators/audit", audit_payload),
    ):
        anon_resp = await client.post(path, json=payload)
        assert anon_resp.status_code == 200, f"Failed on {path}: {anon_resp.text}"
        assert anon_resp.json()["calculation_id"] is None

    # Authenticated calls with save=True persist calculation_id
    saved_ids: list[str] = []
    for path, payload in (
        ("/api/v1/calculators/thermal", thermal_payload),
        ("/api/v1/calculators/solar", solar_payload),
        ("/api/v1/calculators/electrical", electrical_payload),
        ("/api/v1/calculators/audit", audit_payload),
    ):
        auth_resp = await client.post(path, json=payload, headers=student_headers)
        assert auth_resp.status_code == 200
        body = auth_resp.json()
        assert body["calculation_id"] is not None
        saved_ids.append(body["calculation_id"])

    # Authenticated call with save_to_history=False does NOT persist
    nosave_resp = await client.post(
        "/api/v1/calculators/thermal",
        json={**thermal_payload, "save": False},
        headers=student_headers,
    )
    assert nosave_resp.status_code == 200
    assert nosave_resp.json()["calculation_id"] is None

    # History list returns all 4 saved calculations
    hist_resp = await client.get("/api/v1/calculators/history", headers=student_headers)
    assert hist_resp.status_code == 200
    hist = hist_resp.json()
    assert hist["total"] == 4
    assert len(hist["items"]) == 4

    # Filter by module_type & pagination
    thermal_hist = await client.get(
        "/api/v1/calculators/history",
        params={"module_type": "thermal", "limit": 1, "offset": 0},
        headers=student_headers,
    )
    assert thermal_hist.status_code == 200
    assert thermal_hist.json()["total"] == 1
    assert thermal_hist.json()["items"][0]["module_type"] == "thermal"


@pytest.mark.asyncio
async def test_calculator_physical_bounds_422(client: AsyncClient) -> None:
    """Physical boundary violations return 422 via both canonical and E2E alias payloads."""
    invalid_cases = [
        ("/api/v1/calculators/thermal", {"steam_pressure_mpa": 13.0, "steam_temp_c": 120.0}),
        ("/api/v1/calculators/thermal", {"steam_pressure_mpa": -5.0}),
        ("/api/v1/calculators/thermal", {"turbine_efficiency": 1.25}),
        ("/api/v1/calculators/solar", {"daily_load_kwh": -20.0}),
        ("/api/v1/calculators/solar", {"performance_ratio": 1.35}),
        ("/api/v1/calculators/solar", {"region": "custom"}),
        ("/api/v1/calculators/electrical", {"cos_phi": 1.15}),
        ("/api/v1/calculators/electrical", {"cos_phi": 0.0}),
        ("/api/v1/calculators/electrical", {"active_power_kw": -250.0}),
        ("/api/v1/calculators/audit", {"indoor_temp_c": 10.0, "outdoor_temp_c": 15.0}),
        ("/api/v1/calculators/audit", {"floor_area_m2": -500.0}),
    ]
    for path, payload in invalid_cases:
        resp = await client.post(path, json=payload)
        assert resp.status_code == 422, f"Expected 422 for {path} with {payload}, got {resp.status_code}"


@pytest.mark.asyncio
async def test_history_get_delete_and_cross_user_idor_isolation(
    client: AsyncClient,
    student_headers: dict[str, str],
    engineer_headers: dict[str, str],
) -> None:
    """History requires auth and strictly isolates records per user (IDOR -> 404)."""
    assert (await client.get("/api/v1/calculators/history")).status_code == 401

    create_resp = await client.post(
        "/api/v1/calculators/solar",
        json={"region": "bukhara", "daily_demand_kwh": 80.0, "save_to_history": True},
        headers=student_headers,
    )
    assert create_resp.status_code == 200
    calc_id = create_resp.json()["calculation_id"]
    assert calc_id is not None

    # Owner can GET
    get_own = await client.get(f"/api/v1/calculators/history/{calc_id}", headers=student_headers)
    assert get_own.status_code == 200
    assert get_own.json()["id"] == calc_id

    # Cross-user IDOR: engineer gets 404 on GET and DELETE
    get_idor = await client.get(f"/api/v1/calculators/history/{calc_id}", headers=engineer_headers)
    assert get_idor.status_code == 404
    del_idor = await client.delete(
        f"/api/v1/calculators/history/{calc_id}", headers=engineer_headers
    )
    assert del_idor.status_code == 404

    # Owner can DELETE -> 204, then GET -> 404
    del_own = await client.delete(f"/api/v1/calculators/history/{calc_id}", headers=student_headers)
    assert del_own.status_code == 204
    get_after_del = await client.get(
        f"/api/v1/calculators/history/{calc_id}", headers=student_headers
    )
    assert get_after_del.status_code == 404

    # Deleting non-existent ID returns 404
    assert (
        await client.delete(f"/api/v1/calculators/history/{uuid4()}", headers=student_headers)
    ).status_code == 404
