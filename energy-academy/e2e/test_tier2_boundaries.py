"""Tier 2: Boundary, physical validation, security/RBAC/IDOR, and edge-case E2E tests.

Strictly opaque-box: asserts exact HTTP error contracts (400/401/403/404/422)
and domain invariants without tautologies.
"""

from __future__ import annotations

import uuid
from collections.abc import Callable
from typing import Any

import httpx
import pytest

from helpers import assert_json_response, assert_non_empty_text, extract_id


@pytest.mark.tier2
@pytest.mark.parametrize(
    ("case_name", "payload"),
    [
        (
            "superheat_below_saturation",
            {
                "steam_pressure_mpa": 13.0,
                "steam_temp_c": 120.0,  # Saturation temp at 13 MPa is ~331 C
                "condenser_pressure_kpa": 5.0,
                "steam_mass_flow_kgs": 100.0,
                "turbine_efficiency": 0.86,
                "boiler_efficiency": 0.92,
                "generator_efficiency": 0.98,
                "fuel_lhv_mj_kg": 35.0,
            },
        ),
        (
            "negative_pressure",
            {
                "steam_pressure_mpa": -5.0,
                "steam_temp_c": 540.0,
                "condenser_pressure_kpa": 5.0,
                "steam_mass_flow_kgs": 100.0,
                "turbine_efficiency": 0.86,
                "boiler_efficiency": 0.92,
                "generator_efficiency": 0.98,
                "fuel_lhv_mj_kg": 35.0,
            },
        ),
        (
            "efficiency_over_unity",
            {
                "steam_pressure_mpa": 13.0,
                "steam_temp_c": 540.0,
                "condenser_pressure_kpa": 5.0,
                "steam_mass_flow_kgs": 100.0,
                "turbine_efficiency": 1.25,
                "boiler_efficiency": 0.92,
                "generator_efficiency": 0.98,
                "fuel_lhv_mj_kg": 35.0,
            },
        ),
    ],
)
def test_t2_thermal_physical_bounds_rejected_422(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
    case_name: str,
    payload: dict[str, Any],
) -> None:
    """Thermal calculator must reject physically impossible steam/efficiency inputs with 422."""
    resp = http_client.post(
        "/calculators/thermal",
        headers=student_auth["headers"],
        json=payload,
    )
    assert resp.status_code == 422, (
        f"Case '{case_name}': expected 422 Unprocessable Entity, got {resp.status_code}: {resp.text[:400]}"
    )


@pytest.mark.tier2
@pytest.mark.parametrize(
    ("case_name", "payload"),
    [
        (
            "cos_phi_greater_than_one",
            {
                "active_power_kw": 500.0,
                "voltage_kv": 10.0,
                "cos_phi": 1.15,
                "target_cos_phi": 0.95,
                "line_length_km": 2.0,
                "cable_material": "copper",
                "transformer_rated_kva": 1000.0,
            },
        ),
        (
            "cos_phi_non_positive",
            {
                "active_power_kw": 500.0,
                "voltage_kv": 10.0,
                "cos_phi": 0.0,
                "target_cos_phi": 0.95,
                "line_length_km": 2.0,
                "cable_material": "copper",
                "transformer_rated_kva": 1000.0,
            },
        ),
        (
            "negative_active_power",
            {
                "active_power_kw": -250.0,
                "voltage_kv": 10.0,
                "cos_phi": 0.85,
                "target_cos_phi": 0.95,
                "line_length_km": 2.0,
                "cable_material": "copper",
                "transformer_rated_kva": 1000.0,
            },
        ),
    ],
)
def test_t2_electrical_physical_bounds_rejected_422(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
    case_name: str,
    payload: dict[str, Any],
) -> None:
    """Electrical calculator must reject cos_phi outside (0, 1] or negative power with 422."""
    resp = http_client.post(
        "/calculators/electrical",
        headers=student_auth["headers"],
        json=payload,
    )
    assert resp.status_code == 422, (
        f"Case '{case_name}': expected 422 Unprocessable Entity, got {resp.status_code}: {resp.text[:400]}"
    )


@pytest.mark.tier2
@pytest.mark.parametrize(
    ("case_name", "payload"),
    [
        (
            "indoor_temp_not_above_outdoor",
            {
                "floor_area_m2": 1500.0,
                "indoor_temp_c": 10.0,
                "outdoor_temp_c": 15.0,
                "annual_energy_kwh": 200000.0,
                "electricity_tariff_usd": 0.07,
                "wall_area_m2": 800.0,
                "wall_u_value": 0.6,
                "roof_area_m2": 1500.0,
                "roof_u_value": 0.4,
                "window_area_m2": 200.0,
                "window_u_value": 2.2,
                "ecms": [],
            },
        ),
        (
            "negative_floor_area",
            {
                "floor_area_m2": -500.0,
                "indoor_temp_c": 20.0,
                "outdoor_temp_c": -5.0,
                "annual_energy_kwh": 200000.0,
                "electricity_tariff_usd": 0.07,
                "wall_area_m2": 800.0,
                "wall_u_value": 0.6,
                "roof_area_m2": 1500.0,
                "roof_u_value": 0.4,
                "window_area_m2": 200.0,
                "window_u_value": 2.2,
                "ecms": [],
            },
        ),
    ],
)
def test_t2_audit_physical_bounds_rejected_422(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
    case_name: str,
    payload: dict[str, Any],
) -> None:
    """Energy audit calculator must reject indoor_temp <= outdoor_temp or negative area with 422."""
    resp = http_client.post(
        "/calculators/audit",
        headers=student_auth["headers"],
        json=payload,
    )
    assert resp.status_code == 422, (
        f"Case '{case_name}': expected 422 Unprocessable Entity, got {resp.status_code}: {resp.text[:400]}"
    )


@pytest.mark.tier2
@pytest.mark.parametrize(
    ("case_name", "payload"),
    [
        (
            "negative_daily_load",
            {
                "region": "tashkent",
                "daily_load_kwh": -20.0,
                "panel_watt_peak": 550.0,
                "performance_ratio": 0.78,
                "electricity_tariff_usd": 0.06,
                "capex_per_kwp_usd": 850.0,
            },
        ),
        (
            "invalid_performance_ratio",
            {
                "region": "tashkent",
                "daily_load_kwh": 50.0,
                "panel_watt_peak": 550.0,
                "performance_ratio": 1.35,
                "electricity_tariff_usd": 0.06,
                "capex_per_kwp_usd": 850.0,
            },
        ),
    ],
)
def test_t2_solar_physical_bounds_rejected_422(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
    case_name: str,
    payload: dict[str, Any],
) -> None:
    """Solar calculator must reject negative daily load or efficiency > 1 with 422."""
    resp = http_client.post(
        "/calculators/solar",
        headers=student_auth["headers"],
        json=payload,
    )
    assert resp.status_code == 422, (
        f"Case '{case_name}': expected 422 Unprocessable Entity, got {resp.status_code}: {resp.text[:400]}"
    )


@pytest.mark.tier2
@pytest.mark.parametrize(
    "endpoint",
    [
        "/auth/me",
        "/progress/summary",
        "/calculators/history",
        "/labs/sessions",
        "/ai-tutor/conversations",
    ],
)
def test_t2_unauthenticated_and_malformed_token_rejected_401(
    http_client: httpx.Client,
    endpoint: str,
) -> None:
    """Protected endpoints must reject missing or malformed Bearer tokens with 401."""
    no_auth_resp = http_client.get(endpoint)
    assert no_auth_resp.status_code == 401, (
        f"Expected 401 without token on {endpoint}, got {no_auth_resp.status_code}"
    )

    bad_auth_resp = http_client.get(
        endpoint,
        headers={"Authorization": "Bearer malformed.invalid.jwt.token"},
    )
    assert bad_auth_resp.status_code == 401, (
        f"Expected 401 with malformed token on {endpoint}, got {bad_auth_resp.status_code}"
    )


@pytest.mark.tier2
def test_t2_student_forbidden_on_admin_endpoints_403(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """A student role must receive 403 Forbidden on admin-only course creation and HITL decision."""
    headers = student_auth["headers"]

    course_resp = http_client.post(
        "/courses",
        headers=headers,
        json={
            "slug": f"unauthorized-course-{uuid.uuid4().hex[:8]}",
            "module_type": "thermal",
            "title": {"uz": "Test", "ru": "Тест", "en": "Test"},
            "description": {"uz": "Test", "ru": "Тест", "en": "Test"},
        },
    )
    assert course_resp.status_code == 403, (
        f"Expected 403 for student POST /courses, got {course_resp.status_code}: {course_resp.text[:300]}"
    )

    fake_approval_id = str(uuid.uuid4())
    approval_resp = http_client.post(
        f"/research/approvals/{fake_approval_id}/decision",
        headers=headers,
        json={"decision": "approved", "notes": "Student should not approve"},
    )
    assert approval_resp.status_code == 403, (
        f"Expected 403 for student POST /research/approvals/{{id}}/decision, "
        f"got {approval_resp.status_code}: {approval_resp.text[:300]}"
    )


@pytest.mark.tier2
def test_t2_revoked_refresh_token_rejected_after_logout(
    http_client: httpx.Client,
    register_and_login: Callable[..., dict[str, Any]],
) -> None:
    """After POST /auth/logout, reusing the revoked refresh token must fail with 401."""
    auth = register_and_login(role="student", preferred_lang="en")

    logout_resp = http_client.post(
        "/auth/logout",
        headers=auth["headers"],
        json={"refresh_token": auth["refresh_token"]},
    )
    assert logout_resp.status_code in (200, 204)

    reuse_resp = http_client.post(
        "/auth/refresh",
        json={"refresh_token": auth["refresh_token"]},
    )
    assert reuse_resp.status_code == 401, (
        f"Expected 401 when reusing revoked refresh token, got {reuse_resp.status_code}: {reuse_resp.text[:300]}"
    )


@pytest.mark.tier2
def test_t2_idor_isolation_across_users(
    http_client: httpx.Client,
    register_and_login: Callable[..., dict[str, Any]],
) -> None:
    """User B must not GET or DELETE User A's calculator history, lab session, or AI conversation."""
    user_a = register_and_login(role="student", preferred_lang="uz")
    user_b = register_and_login(role="student", preferred_lang="en")

    # 1. Calculator history owned by User A
    calc_resp = http_client.post(
        "/calculators/solar",
        headers=user_a["headers"],
        json={
            "region": "tashkent",
            "daily_load_kwh": 35.0,
            "panel_watt_peak": 550.0,
            "performance_ratio": 0.78,
            "electricity_tariff_usd": 0.06,
            "capex_per_kwp_usd": 850.0,
            "save": True,
        },
    )
    calc_data = assert_json_response(calc_resp, expected_statuses=(200, 201))
    if any(k in calc_data for k in ("id", "calculation_id")):
        calc_id = extract_id(calc_data)
    else:
        hist = assert_json_response(
            http_client.get("/calculators/history", headers=user_a["headers"]),
            expected_statuses=(200,),
        )
        calc_id = extract_id(hist["items"][0])

    assert http_client.get(f"/calculators/history/{calc_id}", headers=user_b["headers"]).status_code in (403, 404)
    assert http_client.delete(f"/calculators/history/{calc_id}", headers=user_b["headers"]).status_code in (403, 404)

    # 2. 3D Lab session owned by User A
    lab_resp = http_client.post(
        "/labs/sessions",
        headers=user_a["headers"],
        json={
            "lab_type": "thermal_turbine",
            "name": "User A Private Turbine Session",
            "parameters": {"steam_pressure_mpa": 12.0, "steam_temp_c": 530.0},
        },
    )
    lab_id = extract_id(assert_json_response(lab_resp, expected_statuses=(200, 201)))

    assert http_client.get(f"/labs/sessions/{lab_id}", headers=user_b["headers"]).status_code in (403, 404)
    assert http_client.delete(f"/labs/sessions/{lab_id}", headers=user_b["headers"]).status_code in (403, 404)

    # 3. AI Tutor conversation owned by User A
    conv_resp = http_client.post(
        "/ai-tutor/conversations",
        headers=user_a["headers"],
        json={"title": "User A Private Tutor Chat", "topic_module": "solar", "lang": "uz"},
    )
    conv_id = extract_id(assert_json_response(conv_resp, expected_statuses=(200, 201)))

    assert http_client.get(f"/ai-tutor/conversations/{conv_id}", headers=user_b["headers"]).status_code in (403, 404)
    assert http_client.delete(f"/ai-tutor/conversations/{conv_id}", headers=user_b["headers"]).status_code in (403, 404)


@pytest.mark.tier2
def test_t2_copyright_excerpt_only_guard(
    research_http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """Copyrighted textbook without translation permission must enforce excerpt_only mode."""
    long_text = " ".join(
        [
            "Глава 4. Паровые турбины высокого давления. Расчет теплового баланса турбины мощностью 300 МВт "
            "при начальном давлении пара 24 МПа и температуре 565 °C."
        ]
        * 12
    )
    resp = research_http_client.post(
        "/research/translate",
        headers=student_auth["headers"],
        json={
            "text": long_text,
            "source_lang": "ru",
            "target_lang": "uz",
            "license": "All Rights Reserved",
            "copyright_mode": "excerpt_only",
            "is_copyrighted_book": True,
        },
    )
    assert resp.status_code in (200, 201, 403), (
        f"Unexpected status for copyrighted translation request: {resp.status_code} {resp.text[:400]}"
    )
    if resp.status_code in (200, 201):
        data = resp.json()
        mode = data.get("copyright_mode") or data.get("translation_mode") or data.get("mode")
        assert mode == "excerpt_only", (
            f"Copyrighted textbook must enforce copyright_mode='excerpt_only', got '{mode}' in {data}"
        )


@pytest.mark.tier2
def test_t2_formula_and_si_unit_preservation_edge_case(
    research_http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """Translation must preserve mathematical formulas and SI engineering units intact."""
    source_text = (
        "Термический КПД идеального цикла Карно определяется формулой η = 1 - T_2/T_1. "
        "При давлении 13 MPa, мощности 250 kW, энтальпии 3450 kJ/kg, температуре 540 °C "
        "выбросы CO2 снижаются на 12%."
    )
    resp = research_http_client.post(
        "/research/translate",
        headers=student_auth["headers"],
        json={
            "text": source_text,
            "source_lang": "ru",
            "target_lang": "uz",
        },
    )
    data = assert_json_response(resp, expected_statuses=(200, 201))
    translated = assert_non_empty_text(
        data,
        ("translated_text", "translation", "uz_text", "output_text", "text"),
        label="translated_text",
    )

    for token in ("T_2/T_1", "13", "250", "3450", "540", "°C", "CO2"):
        assert token in translated, (
            f"Formula/SI token '{token}' was corrupted or lost during translation: {translated}"
        )
    translated_lower = translated.lower()
    for unit_variants in (("mpa", "мпа"), ("kw", "квт"), ("kj/kg", "кдж/кг")):
        assert any(u in translated_lower for u in unit_variants), (
            f"SI unit {unit_variants} missing from translated text: {translated}"
        )


@pytest.mark.tier2
@pytest.mark.parametrize(
    ("endpoint", "payload"),
    [
        ("/research/search", {"query": "   ", "category": "thermal_power"}),
        ("/research/tutor/query", {"query": "", "lang": "uz"}),
        ("/research/translate", {"text": "   ", "source_lang": "ru", "target_lang": "uz"}),
    ],
)
def test_t2_empty_or_whitespace_research_queries_rejected(
    http_client: httpx.Client,
    student_auth: dict[str, Any],
    endpoint: str,
    payload: dict[str, Any],
) -> None:
    """Empty or whitespace-only search, RAG tutor, or translate inputs must return 400 or 422."""
    resp = http_client.post(endpoint, headers=student_auth["headers"], json=payload)
    assert resp.status_code in (400, 422), (
        f"Expected 400/422 for blank query on {endpoint}, got {resp.status_code}: {resp.text[:300]}"
    )
