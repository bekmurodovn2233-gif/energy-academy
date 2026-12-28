"""Dimension 5 Tests — Engineering Validation Agent (Formula Preservation, SI Units & Physical Bounds)."""

from __future__ import annotations

import pytest

from app.agents.translation_agent import TranslationResult
from app.agents.validation_agent import EngineeringValidationAgent


@pytest.mark.asyncio
async def test_validation_agent_passes_exact_formulas_and_si_units() -> None:
    agent = EngineeringValidationAgent()
    src = (
        "Расчет котла и турбины:\n"
        "η_k = Q_1 / Q_r^p\n"
        "P = m·(h_1 - h_2)\n"
        "Q = Σ U_i A_i ΔT\n"
        "Параметры: 13.8 МПа, 3420 кДж/кг, 1200 кВт·ч, КПД 91.5%."
    )
    tr = TranslationResult(
        source_lang="ru",
        target_lang="uz",
        uzbek_title="Qozon va turbina hisobi",
        translated_text=(
            "Qozon va turbina hisobi:\n"
            "η_k = Q_1 / Q_r^p\n"
            "P = m·(h_1 - h_2)\n"
            "Q = Σ U_i A_i ΔT\n"
            "Parametrlar: 13.8 MPa, 3420 kJ/kg, 1200 kVt·soat, FIK 91.5%."
        ),
        translation_status="translated",
        engine_used="glossary_engine",
        preserved_formulas=["η_k = Q_1 / Q_r^p", "P = m·(h_1 - h_2)", "Q = Σ U_i A_i ΔT"],
        terminology_pairs=[{"ru": "котел", "uz": "qozon"}],
    )

    report = await agent.validate(src, tr)
    assert report.passed is True
    assert report.formula_match_rate == 1.0
    assert report.si_unit_integrity is True
    assert report.physical_bounds_ok is True
    assert report.terminology_consistent is True
    assert report.score == 1.0
    assert report.issues == []


@pytest.mark.asyncio
async def test_validation_agent_detects_corrupted_formula_and_missing_si_unit() -> None:
    agent = EngineeringValidationAgent()
    src = "Формула: η_k = Q_1 / Q_r^p при давлении 13 МПа и 3420 кДж/кг."
    tr = TranslationResult(
        source_lang="ru",
        target_lang="uz",
        uzbek_title="Hisob",
        translated_text="Formula: η_k = Q_2 / Q_r^p bosim 13 bar.",
        translation_status="translated",
        engine_used="glossary_engine",
    )

    report = await agent.validate(src, tr, source_formulas=["η_k = Q_1 / Q_r^p"])
    assert report.passed is False
    assert report.formula_match_rate == 0.0
    assert report.si_unit_integrity is False
    codes = {i.code for i in report.issues}
    assert "formula_missing_or_corrupted" in codes
    assert "si_unit_missing" in codes


@pytest.mark.asyncio
async def test_validation_agent_rejects_physical_impossibilities() -> None:
    agent = EngineeringValidationAgent()
    src = "Аномальные данные: η = 115%, T = -20 K, P = -5 MPa."
    tr = TranslationResult(
        source_lang="ru",
        target_lang="uz",
        uzbek_title="Anomal ma'lumotlar",
        translated_text="Anomal ma'lumotlar: η = 115%, T = -20 K, P = -5 MPa.",
        translation_status="translated",
        engine_used="glossary_engine",
    )

    report = await agent.validate(src, tr, source_formulas=[])
    assert report.passed is False
    assert report.physical_bounds_ok is False
    codes = {i.code for i in report.issues}
    assert "physical_bound_efficiency" in codes
    assert "physical_bound_temperature" in codes
    assert "physical_bound_pressure" in codes
