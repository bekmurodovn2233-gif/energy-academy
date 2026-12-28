"""Tier 4: 8 Real-World Application Scenarios (end-to-end engineering & browser workflows).

Directly implements the 8 scenarios specified in TEST_INFRA.md.
Strictly opaque-box: zero internal imports.
"""

from __future__ import annotations

import uuid
from collections.abc import Callable
from typing import Any

import httpx
import pytest

from helpers import (
    assert_bounded_number,
    assert_json_response,
    assert_non_empty_text,
    assert_pagination_envelope,
    assert_positive_number,
    extract_id,
    extract_list,
    find_numeric,
)


@pytest.mark.tier4
def test_scenario_1_uzbek_student_solar_pv_journey(
    http_client: httpx.Client,
    register_and_login: Callable[..., dict[str, Any]],
) -> None:
    """Scenario 1: Uzbek student Tashkent 50 kWh/day Solar PV design + history + lesson/quiz + progress."""
    auth = register_and_login(role="student", preferred_lang="uz")
    headers = auth["headers"]

    # 1. Inspect Uzbekistan PSH regions
    regions = extract_list(
        assert_json_response(
            http_client.get("/calculators/solar/regions", headers=headers),
            expected_statuses=(200,),
        )
    )
    assert any("tashkent" in str(r).lower() or "toshkent" in str(r).lower() for r in regions), (
        f"Tashkent PSH region missing: {regions}"
    )

    # 2. Design 50 kWh/day Solar PV system for Tashkent
    solar_data = assert_json_response(
        http_client.post(
            "/calculators/solar",
            headers=headers,
            json={
                "region": "tashkent",
                "daily_load_kwh": 50.0,
                "panel_watt_peak": 550.0,
                "performance_ratio": 0.78,
                "electricity_tariff_usd": 0.06,
                "capex_per_kwp_usd": 850.0,
                "save": True,
            },
        ),
        expected_statuses=(200, 201),
    )

    kwp = assert_bounded_number(
        solar_data,
        ("installed_capacity_kwp", "system_size_kwp", "capacity_kwp", "kwp", "pv_capacity_kwp"),
        low=5.0,
        high=40.0,
        label="tashkent_50kwh_kwp",
    )
    panels = assert_positive_number(
        solar_data,
        ("panel_count", "num_panels", "panels_count", "panels"),
        label="panel_count",
    )
    assert panels >= 10, f"Expected >= 10 panels for {kwp} kWp system, got {panels}"

    annual_kwh = assert_positive_number(
        solar_data,
        ("annual_generation_kwh", "annual_yield_kwh", "yearly_generation_kwh", "annual_energy_kwh"),
        label="annual_generation_kwh",
    )
    assert annual_kwh >= 10000.0, f"Expected >= 10,000 kWh/yr for 50 kWh/day design, got {annual_kwh}"

    assert_positive_number(
        solar_data,
        ("payback_years", "simple_payback_years", "payback_period_years", "lcoe_usd_kwh"),
        label="solar_economics",
    )

    # 3. Verify persistence in calculator history
    hist = assert_json_response(
        http_client.get("/calculators/history", headers=headers),
        expected_statuses=(200,),
    )
    hist_items = assert_pagination_envelope(hist)
    assert len(hist_items) >= 1

    # 4. Complete a solar lesson & quiz, verify dashboard progress summary
    courses = extract_list(
        assert_json_response(http_client.get("/courses", headers=headers), expected_statuses=(200,))
    )
    solar_course = next(
        (c for c in courses if "solar" in str(c.get("module_type", "")).lower() or "solar" in str(c.get("slug", "")).lower()),
        courses[0],
    )
    course_detail = assert_json_response(
        http_client.get(f"/courses/{solar_course['slug']}", headers=headers),
        expected_statuses=(200,),
    )
    lessons = extract_list(course_detail, list_keys=("lessons", "items"))
    lesson_id = extract_id(lessons[0])
    lesson_detail = assert_json_response(
        http_client.get(f"/courses/lessons/{lesson_id}", headers=headers),
        expected_statuses=(200,),
    )

    assert http_client.post(f"/courses/lessons/{lesson_id}/complete", headers=headers).status_code in (200, 201)

    quiz_questions = (
        lesson_detail.get("quiz")
        or lesson_detail.get("quizzes")
        or lesson_detail.get("quiz_questions")
        or lesson_detail.get("questions")
        or []
    )
    if isinstance(quiz_questions, dict):
        quiz_questions = quiz_questions.get("questions") or quiz_questions.get("items") or []
    answers = [
        {"question_id": (q.get("id") if isinstance(q, dict) else idx), "selected_index": 0, "answer_index": 0}
        for idx, q in enumerate(quiz_questions)
    ] or [{"question_id": 0, "selected_index": 0}]

    assert_json_response(
        http_client.post(f"/courses/lessons/{lesson_id}/quiz", headers=headers, json={"answers": answers}),
        expected_statuses=(200, 201),
    )

    progress = assert_json_response(
        http_client.get("/progress/summary", headers=headers),
        expected_statuses=(200,),
    )
    completed = assert_positive_number(
        progress,
        ("completed_lessons", "lessons_completed", "completed_count", "total_completed"),
        label="completed_lessons",
    )
    assert completed >= 1


@pytest.mark.tier4
def test_scenario_2_thermal_engineer_rankine_optimization(
    http_client: httpx.Client,
    register_and_login: Callable[..., dict[str, Any]],
) -> None:
    """Scenario 2: Engineer Rankine cycle sensitivity sweep (9 MPa/500 C vs 13 MPa/540 C) + thermal_turbine 3D lab."""
    auth = register_and_login(role="engineer", preferred_lang="ru")
    headers = auth["headers"]

    baseline = assert_json_response(
        http_client.post(
            "/calculators/thermal",
            headers=headers,
            json={
                "steam_pressure_mpa": 9.0,
                "steam_temp_c": 500.0,
                "condenser_pressure_kpa": 5.0,
                "steam_mass_flow_kgs": 100.0,
                "turbine_efficiency": 0.86,
                "boiler_efficiency": 0.92,
                "generator_efficiency": 0.98,
                "fuel_lhv_mj_kg": 35.0,
                "save": True,
            },
        ),
        expected_statuses=(200, 201),
    )

    optimized = assert_json_response(
        http_client.post(
            "/calculators/thermal",
            headers=headers,
            json={
                "steam_pressure_mpa": 13.0,
                "steam_temp_c": 540.0,
                "condenser_pressure_kpa": 5.0,
                "steam_mass_flow_kgs": 100.0,
                "turbine_efficiency": 0.86,
                "boiler_efficiency": 0.92,
                "generator_efficiency": 0.98,
                "fuel_lhv_mj_kg": 35.0,
                "save": True,
            },
        ),
        expected_statuses=(200, 201),
    )

    eff_keys = ("cycle_efficiency", "thermal_efficiency", "net_efficiency", "plant_efficiency", "efficiency_pct", "efficiency")
    eff_base = assert_positive_number(baseline, eff_keys, label="baseline_efficiency")
    eff_opt = assert_positive_number(optimized, eff_keys, label="optimized_efficiency")
    assert eff_opt >= eff_base, (
        f"Increasing steam parameters from 9 MPa/500 C to 13 MPa/540 C should improve Rankine efficiency "
        f"(baseline={eff_base}, optimized={eff_opt})"
    )

    # Save matching thermal_turbine 3D lab session
    lab_resp = http_client.post(
        "/labs/sessions",
        headers=headers,
        json={
            "lab_type": "thermal_turbine",
            "name": "Optimized 13 MPa / 540 C Turbine",
            "parameters": {
                "steam_pressure_mpa": 13.0,
                "steam_temp_c": 540.0,
                "condenser_pressure_kpa": 5.0,
                "steam_mass_flow_kgs": 100.0,
            },
        },
    )
    lab = assert_json_response(lab_resp, expected_statuses=(200, 201))
    lab_id = extract_id(lab)

    fetched_lab = assert_json_response(
        http_client.get(f"/labs/sessions/{lab_id}", headers=headers),
        expected_statuses=(200,),
    )
    assert fetched_lab.get("lab_type") == "thermal_turbine"


@pytest.mark.tier4
def test_scenario_3_electrical_engineer_substation_sizing(
    http_client: httpx.Client,
    register_and_login: Callable[..., dict[str, Any]],
) -> None:
    """Scenario 3: 110/10 kV industrial substation sizing, cable selection, capacitor bank, + substation_110kv 3D lab."""
    auth = register_and_login(role="engineer", preferred_lang="en")
    headers = auth["headers"]

    elec = assert_json_response(
        http_client.post(
            "/calculators/electrical",
            headers=headers,
            json={
                "active_power_kw": 1200.0,
                "voltage_kv": 10.0,
                "cos_phi": 0.80,
                "target_cos_phi": 0.95,
                "line_length_km": 3.0,
                "cable_material": "copper",
                "transformer_rated_kva": 2500.0,
                "save": True,
            },
        ),
        expected_statuses=(200, 201),
    )

    s_kva = assert_positive_number(
        elec,
        ("apparent_power_kva", "apparent_power_s_kva", "s_kva", "apparent_power"),
        label="apparent_power_kva",
    )
    # Physical invariant: S = P / cos_phi = 1200 / 0.80 = 1500 kVA
    assert 1450.0 <= s_kva <= 1550.0, f"Expected S ~= 1500 kVA for P=1200 kW, cos_phi=0.80, got {s_kva}"

    assert_positive_number(
        elec,
        ("reactive_power_kvar", "q_kvar", "reactive_power"),
        label="reactive_power_kvar",
    )
    assert_positive_number(
        elec,
        ("line_current_a", "current_a", "load_current_a", "i_line_a"),
        label="line_current_a",
    )
    assert_bounded_number(
        elec,
        ("voltage_drop_pct", "delta_u_pct", "voltage_drop_percent"),
        low=0.0,
        high=25.0,
        label="voltage_drop_pct",
    )
    assert_positive_number(
        elec,
        ("capacitor_bank_kvar", "compensation_kvar", "qc_kvar", "reactive_compensation_kvar"),
        label="capacitor_bank_kvar",
    )

    lab = assert_json_response(
        http_client.post(
            "/labs/sessions",
            headers=headers,
            json={
                "lab_type": "substation_110kv",
                "name": "Industrial 110/10 kV Substation 2500 kVA",
                "parameters": {
                    "primary_kv": 110.0,
                    "secondary_kv": 10.0,
                    "active_power_kw": 1200.0,
                    "cos_phi": 0.95,
                },
            },
        ),
        expected_statuses=(200, 201),
    )
    lab_id = extract_id(lab)
    fetched = assert_json_response(
        http_client.get(f"/labs/sessions/{lab_id}", headers=headers),
        expected_statuses=(200,),
    )
    assert fetched.get("lab_type") == "substation_110kv"


@pytest.mark.tier4
def test_scenario_4_iso50002_factory_energy_audit(
    http_client: httpx.Client,
    register_and_login: Callable[..., dict[str, Any]],
) -> None:
    """Scenario 4: ISO 50002 factory envelope heat loss + LED/VFD/Insulation ECM portfolio ROI & CO2."""
    auth = register_and_login(role="engineer", preferred_lang="uz")
    headers = auth["headers"]

    audit = assert_json_response(
        http_client.post(
            "/calculators/audit",
            headers=headers,
            json={
                "floor_area_m2": 5000.0,
                "indoor_temp_c": 20.0,
                "outdoor_temp_c": -8.0,
                "annual_energy_kwh": 950000.0,
                "electricity_tariff_usd": 0.08,
                "wall_area_m2": 2200.0,
                "wall_u_value": 0.70,
                "roof_area_m2": 5000.0,
                "roof_u_value": 0.45,
                "window_area_m2": 450.0,
                "window_u_value": 2.6,
                "ecms": [
                    {
                        "name": "Factory LED High-Bay Retrofit",
                        "category": "led",
                        "capex_usd": 25000.0,
                        "annual_savings_kwh": 120000.0,
                    },
                    {
                        "name": "Compressor & Pump VFD Drives",
                        "category": "vfd",
                        "capex_usd": 35000.0,
                        "annual_savings_kwh": 165000.0,
                    },
                    {
                        "name": "Roof & Wall Thermal Insulation",
                        "category": "insulation",
                        "capex_usd": 45000.0,
                        "annual_savings_kwh": 140000.0,
                    },
                ],
                "save": True,
            },
        ),
        expected_statuses=(200, 201),
    )

    assert_positive_number(
        audit,
        ("heat_loss_kw", "envelope_heat_loss_kw", "total_heat_loss_kw", "heat_loss_w", "envelope_heat_loss_w"),
        label="envelope_heat_loss",
    )
    assert_positive_number(
        audit,
        ("sec_kwh_m2", "specific_energy_consumption", "sec", "eui_kwh_m2"),
        label="sec_kwh_m2",
    )
    assert_positive_number(
        audit,
        ("total_co2_reduction_tons", "co2_reduction_tons", "annual_co2_savings_tons", "co2_savings_kg"),
        label="co2_reduction",
    )
    roi_or_payback = find_numeric(
        audit,
        ("portfolio_payback_years", "payback_years", "simple_payback_years", "roi_pct", "total_roi_pct"),
    )
    assert roi_or_payback is not None and roi_or_payback > 0, (
        f"Expected positive ROI or payback period in ISO 50002 audit response: {audit}"
    )


@pytest.mark.tier4
def test_scenario_5_autonomous_research_boiler_efficiency(
    research_http_client: httpx.Client,
    student_auth: dict[str, Any],
) -> None:
    """Scenario 5: Live RU+EN autonomous discovery for Uzbek boiler efficiency query -> cited Uzbek response."""
    headers = student_auth["headers"]

    ask_data = assert_json_response(
        research_http_client.post(
            "/research/ask",
            headers=headers,
            json={
                "query": "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
                "category": "boilers_turbines",
                "lang": "uz",
            },
        ),
        expected_statuses=(200, 201),
    )

    answer = assert_non_empty_text(
        ask_data,
        ("answer", "response", "summary", "synthesis", "content"),
        label="uzbek_research_answer",
    )
    assert len(answer) >= 40, f"Research answer unexpectedly short: {answer}"

    sources = ask_data.get("sources") or ask_data.get("citations") or ask_data.get("documents") or []
    assert isinstance(sources, list) and len(sources) >= 1, (
        f"Expected real discovered scientific sources in /research/ask response: {ask_data}"
    )
    first_source = sources[0]
    assert isinstance(first_source, dict), f"Source entry must be a dict: {first_source}"
    assert any(
        first_source.get(k) for k in ("title", "original_title", "doi", "url", "source_url")
    ), f"Source missing bibliographic metadata (title/DOI/URL): {first_source}"


@pytest.mark.tier4
def test_scenario_6_russian_uzbek_translation_validation_history(
    research_http_client: httpx.Client,
    engineer_auth: dict[str, Any],
) -> None:
    """Scenario 6: RU->UZ engineering translation with formula/SI preservation + validation + history retrieval."""
    headers = engineer_auth["headers"]

    russian_excerpt = (
        "Тепловой баланс парового котла: Q = m * c * ΔT. "
        "Термический КПД цикла определяется как η = 1 - T_2/T_1. "
        "При давлении 13 МПа, мощности 300 кВт, энтальпии 3420 кДж/кг и температуре 540 °C (813 K) "
        "удельный расход топлива снижается."
    )

    trans = assert_json_response(
        research_http_client.post(
            "/research/translate",
            headers=headers,
            json={
                "text": russian_excerpt,
                "source_lang": "ru",
                "target_lang": "uz",
            },
        ),
        expected_statuses=(200, 201),
    )

    uz_text = assert_non_empty_text(
        trans,
        ("translated_text", "translation", "uz_text", "output_text", "text"),
        label="uzbek_translation",
    )

    # Verify formula & numeric SI preservation
    for must_keep in ("T_2/T_1", "13", "300", "3420", "540", "°C", "813"):
        assert must_keep in uz_text, f"Token '{must_keep}' lost in RU->UZ translation: {uz_text}"

    # Verify history persistence
    hist_data = assert_json_response(
        research_http_client.get("/research/translations", headers=headers),
        expected_statuses=(200,),
    )
    translations = extract_list(hist_data)
    assert len(translations) >= 1, "Translated engineering passage not found in translation history"


@pytest.mark.tier4
def test_scenario_7_copyright_compliance_and_hitl_approvals(
    research_http_client: httpx.Client,
    student_auth: dict[str, Any],
    admin_auth: dict[str, Any] | None,
) -> None:
    """Scenario 7: Copyrighted book excerpt_only vs CC-BY open-access paper + HITL Approval Queue workflow."""
    headers = student_auth["headers"]

    # 1. Copyrighted book without translation permission -> excerpt_only
    copyrighted_resp = research_http_client.post(
        "/research/translate",
        headers=headers,
        json={
            "text": (
                "Глава 1. Основы теплоэнергетики. Паровые котлы и турбины. "
                "Давление пара P = 14 МПа, температура перегрева T = 560 °C."
            ),
            "source_lang": "ru",
            "target_lang": "uz",
            "license": "All Rights Reserved",
            "copyright_mode": "excerpt_only",
            "is_copyrighted_book": True,
        },
    )
    assert copyrighted_resp.status_code in (200, 201, 403)
    if copyrighted_resp.status_code in (200, 201):
        c_data = copyrighted_resp.json()
        c_mode = c_data.get("copyright_mode") or c_data.get("translation_mode") or c_data.get("mode")
        assert c_mode == "excerpt_only", f"Expected excerpt_only for copyrighted book, got: {c_data}"

    # 2. CC-BY 4.0 Open-Access paper -> full_translation_permitted
    oa_resp = research_http_client.post(
        "/research/translate",
        headers=headers,
        json={
            "text": (
                "Open-access исследование: повышение КПД солнечных фотоэлектрических станций "
                "при мощности 100 кВт и температуре модулей 45 °C."
            ),
            "source_lang": "ru",
            "target_lang": "uz",
            "license": "CC-BY-4.0",
            "copyright_mode": "full_translation_permitted",
        },
    )
    oa_data = assert_json_response(oa_resp, expected_statuses=(200, 201))
    assert_non_empty_text(
        oa_data,
        ("translated_text", "translation", "uz_text", "output_text", "text"),
        label="cc_by_translation",
    )

    # 3. HITL Approval Queue listing + RBAC enforcement
    approvals_data = assert_json_response(
        research_http_client.get("/research/approvals", headers=headers),
        expected_statuses=(200,),
    )
    approvals = extract_list(approvals_data)
    target_approval_id = extract_id(approvals[0]) if approvals else str(uuid.uuid4())

    student_decision = research_http_client.post(
        f"/research/approvals/{target_approval_id}/decision",
        headers=headers,
        json={"decision": "approved", "notes": "Unauthorized student attempt"},
    )
    assert student_decision.status_code == 403, (
        f"Student must receive 403 on HITL approval decision, got {student_decision.status_code}"
    )

    if admin_auth and approvals:
        admin_decision = research_http_client.post(
            f"/research/approvals/{target_approval_id}/decision",
            headers=admin_auth["headers"],
            json={"decision": "approved", "notes": "Approved by E2E admin"},
        )
        assert_json_response(admin_decision, expected_statuses=(200,))


@pytest.mark.tier4
@pytest.mark.browser
def test_scenario_8_browser_full_stack_smoke(
    browser_page: tuple[Any, list[str]],
    web_base_url: str,
    register_and_login: Callable[..., dict[str, Any]],
) -> None:
    """Scenario 8: Playwright Home -> UZ/RU/EN switch -> Login -> Calculator -> 3D Lab -> Research Center (0 page errors)."""
    page, page_errors = browser_page
    auth = register_and_login(role="student", preferred_lang="uz")

    # 1. Home page + trilingual switcher
    page.goto(f"{web_base_url}/", wait_until="networkidle")
    assert len(page.locator("body").inner_text().strip()) > 20

    for lang_btn_text in ("RU", "EN", "UZ"):
        btn = page.get_by_role("button", name=lang_btn_text, exact=True)
        if btn.count() > 0:
            btn.first.click()
            page.wait_for_timeout(150)

    # 2. Login via UI form
    page.goto(f"{web_base_url}/login", wait_until="networkidle")
    username_input = page.locator("input#login-username, input[autocomplete='username'], input[type='text']").first
    password_input = page.locator("input[type='password'], input[name='password']").first
    username_input.fill(auth["username"])
    password_input.fill(auth["password"])
    page.locator("button[type='submit']").first.click()
    page.wait_for_load_state("networkidle")
    page.wait_for_timeout(500)

    # 3. Visit Dashboard, a Module Calculator, 3D Lab, and AI Research Center
    for route in ("/dashboard", "/thermal", "/solar", "/lab", "/research-center"):
        page.goto(f"{web_base_url}{route}", wait_until="networkidle")
        body_text = page.locator("body").inner_text().strip()
        assert len(body_text) > 10, f"Route '{route}' rendered empty body"

    assert page_errors == [], f"Uncaught JS page errors during full-stack browser smoke: {page_errors}"
