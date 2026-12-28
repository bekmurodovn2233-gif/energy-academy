"""Unit tests for the Classic AI Engineering Tutor dual-mode service."""

from __future__ import annotations

import httpx
import pytest
import respx

from app.core.config import settings
from app.services.ai_tutor import (
    GEMINI_API_BASE,
    generate_deterministic_reply,
    generate_tutor_reply,
)


@pytest.mark.parametrize("lang", ["uz", "ru", "en"])
@pytest.mark.parametrize("topic", ["thermal", "solar", "electrical", "audit", "general"])
def test_deterministic_all_modules_and_languages(lang: str, topic: str) -> None:
    """Every (lang, topic_module) pair returns a non-empty structured reply with formulas and followups."""
    reply = generate_deterministic_reply(
        message="Explain the main engineering principles",
        lang=lang,  # type: ignore[arg-type]
        topic_module=topic,  # type: ignore[arg-type]
    )
    assert reply.engine_mode == "deterministic"
    assert len(reply.content) > 40
    assert len(reply.formulas_used) >= 2
    assert len(reply.suggested_followups) == 3


def test_inline_electrical_solver_uz_ru_en() -> None:
    """Electrical inline solver computes apparent power S, reactive power Q, and 3-phase current I."""
    for lang in ("uz", "ru", "en"):
        reply = generate_deterministic_reply(
            message="Calculate for P=100 kW, U=0.4 kV, cos=0.80",
            lang=lang,  # type: ignore[arg-type]
            topic_module="electrical",
        )
        assert reply.engine_mode == "deterministic"
        assert "125.00" in reply.content  # S = 100 / 0.8 = 125 kVA
        assert "75.00" in reply.content  # Q = 100 * tan(arccos(0.8)) = 75 kVAr
        assert "180.42" in reply.content  # I = 100 / (sqrt(3)*0.4*0.8) = 180.42 A
        assert any("S = P / cos" in f for f in reply.formulas_used)


def test_inline_electrical_solver_mw_and_volts() -> None:
    """Electrical solver converts MW and V units cleanly."""
    reply = generate_deterministic_reply(
        message="P=0.2 MW, U=400 V, pf=0.85",
        lang="en",
        topic_module="general",
    )
    assert "200.00 kW" in reply.content
    assert "0.400 kV" in reply.content


def test_inline_thermal_solver() -> None:
    """Thermal inline solver computes 4-state IAPWS-95 enthalpies, Carnot/Rankine efficiency, output MW, and b_e."""
    import re

    for lang in ("uz", "ru", "en"):
        reply = generate_deterministic_reply(
            message="P=13 MPa, T=540 °C, m=120 kg/s",
            lang=lang,  # type: ignore[arg-type]
            topic_module="thermal",
        )
        assert reply.engine_mode == "deterministic"
        assert "13.0" in reply.content
        assert "540" in reply.content
        assert "h₁ =" in reply.content
        assert any("b_e = 122.833" in f for f in reply.formulas_used)

    # Thermodynamic invariants: h1 ~ 3462 kJ/kg at 13 MPa / 540 C, eta_th < eta_Carnot
    reply_nom = generate_deterministic_reply(
        message="P=13 MPa, T=540 °C, m=120 kg/s",
        lang="en",
        topic_module="thermal",
    )
    h1_match = re.search(r"h₁\s*=\s*(\d+(?:\.\d+)?)", reply_nom.content)
    carnot_match = re.search(r"η_Carnot\s*=\s*(\d+(?:\.\d+)?)%", reply_nom.content)
    rankine_match = re.search(r"η_th\s*=\s*(\d+(?:\.\d+)?)%", reply_nom.content)
    be_match = re.search(r"=\s*(\d+(?:\.\d+)?)\s*g c\.e\./kWh", reply_nom.content)
    assert h1_match and carnot_match and rankine_match and be_match
    h1_val = float(h1_match.group(1))
    eta_carnot = float(carnot_match.group(1))
    eta_th = float(rankine_match.group(1))
    be_nom = float(be_match.group(1))
    assert 3430.0 <= h1_val <= 3490.0
    assert 0.0 < eta_th < eta_carnot

    # Higher pressure & temperature strictly increases eta_th and lowers b_e
    reply_high = generate_deterministic_reply(
        message="P=20 MPa, T=580 °C, m=120 kg/s",
        lang="en",
        topic_module="thermal",
    )
    rankine_high = float(re.search(r"η_th\s*=\s*(\d+(?:\.\d+)?)%", reply_high.content).group(1))  # type: ignore[union-attr]
    be_high = float(re.search(r"=\s*(\d+(?:\.\d+)?)\s*g c\.e\./kWh", reply_high.content).group(1))  # type: ignore[union-attr]
    assert rankine_high > eta_th
    assert be_high < be_nom

    # Custom condenser pressure P_cond=10 kPa raises T_cond and lowers eta_th vs 5 kPa
    reply_cond = generate_deterministic_reply(
        message="P=13 MPa, T=540 °C, m=120 kg/s, P_cond=10 kPa",
        lang="en",
        topic_module="thermal",
    )
    assert "10.0 kPa" in reply_cond.content
    rankine_cond = float(re.search(r"η_th\s*=\s*(\d+(?:\.\d+)?)%", reply_cond.content).group(1))  # type: ignore[union-attr]
    assert rankine_cond < eta_th


def test_inline_electrical_solver_high_pf_edge_case() -> None:
    """When cos_phi >= 0.95, capacitor bank Q_c is 0.00 and I_comp == I_line."""
    reply = generate_deterministic_reply(
        message="P=100 kW, U=0.4 kV, cos=0.98",
        lang="en",
        topic_module="electrical",
    )
    assert "Q_c = 0.00 kVAr" in reply.content
    assert "I = 100.00 / (√3 · 0.400 · 0.98) = 147.28 A" in reply.content
    assert "I_comp = 147.28 A" in reply.content


def test_inline_solar_solver() -> None:
    """Solar inline solver computes kWp, 550 Wp panel count, annual kWh, and CO2 savings."""
    for lang in ("uz", "ru", "en"):
        reply = generate_deterministic_reply(
            message="Size PV plant for E=50 kWh, PSH=5.0 h",
            lang=lang,  # type: ignore[arg-type]
            topic_module="solar",
        )
        assert reply.engine_mode == "deterministic"
        assert "12.50" in reply.content  # 50 / (5.0 * 0.8) = 12.50 kWp
        assert "23" in reply.content  # ceil(12500 / 550) = 23 panels
        assert any("P_req" in f for f in reply.formulas_used)


def test_inline_solar_solver_uzbekistan_city_psh_detection() -> None:
    """Solar solver auto-detects regional PSH for Uzbekistan cities when PSH is omitted."""
    reply_bukhara = generate_deterministic_reply(
        message="Design solar PV in Bukhara for E=60 kWh daily load",
        lang="en",
        topic_module="solar",
    )
    assert "PSH = 5.35 h" in reply_bukhara.content

    reply_fergana = generate_deterministic_reply(
        message="Farg'ona uchun E=40 kWh quyosh FES hisoblang",
        lang="uz",
        topic_module="solar",
    )
    assert "PSH = 4.75 soat" in reply_fergana.content


def test_inline_audit_heat_loss_and_ecm_solvers() -> None:
    """Audit inline solver handles both Q=U*A*dT heat loss and ECM CAPEX/savings payback."""
    for lang in ("uz", "ru", "en"):
        heat_reply = generate_deterministic_reply(
            message="U=1.5, A=200, dT=20",
            lang=lang,  # type: ignore[arg-type]
            topic_module="audit",
        )
        assert "6.00" in heat_reply.content  # 1.5 * 200 * 20 / 1000 = 6.00 kW

        ecm_reply = generate_deterministic_reply(
            message="Evaluate ECM with CAPEX=24000, savings=6000",
            lang=lang,  # type: ignore[arg-type]
            topic_module="audit",
        )
        assert "4.00" in ecm_reply.content  # 24000 / 6000 = 4.00 years
        assert "25.0%" in ecm_reply.content  # 6000 / 24000 = 25.0% ROI


def test_general_domain_keyword_routing() -> None:
    """General module routes domain-specific keywords to the right engineering knowledge base."""
    reply_thermal = generate_deterministic_reply(
        message="Bug' qozonlarining FIK qanday oshiriladi?",
        lang="uz",
        topic_module="general",
    )
    assert "Renkin" in reply_thermal.content

    reply_solar = generate_deterministic_reply(
        message="Расскажите про солнечные панели и инвертор в Бухаре",
        lang="ru",
        topic_module="general",
    )
    assert "ФЭС" in reply_solar.content


@pytest.mark.asyncio
async def test_gemini_api_success_mock(monkeypatch: pytest.MonkeyPatch) -> None:
    """When GEMINI_API_KEY is configured and Gemini returns 200, engine_mode is 'gemini'."""
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "test-gemini-key")
    url = f"{GEMINI_API_BASE}/{settings.GEMINI_MODEL}:generateContent"

    with respx.mock(assert_all_called=True) as mock_router:
        mock_router.post(url).mock(
            return_value=httpx.Response(
                200,
                json={
                    "candidates": [
                        {
                            "content": {
                                "parts": [
                                    {
                                        "text": "Rankine cycle thermal efficiency increases with higher live steam pressure."
                                    }
                                ]
                            }
                        }
                    ]
                },
            )
        )

        reply = await generate_tutor_reply(
            message="How does pressure affect Rankine cycle?",
            lang="en",
            topic_module="thermal",
            history=[{"role": "user", "content": "Hello"}, {"role": "assistant", "content": "Hi"}],
        )

    assert reply.engine_mode == "gemini"
    assert "Rankine cycle thermal efficiency" in reply.content
    assert len(reply.suggested_followups) == 3


@pytest.mark.asyncio
async def test_gemini_api_error_falls_back_to_deterministic(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """When Gemini returns 503 or times out, service automatically falls back to deterministic mode."""
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "test-gemini-key")
    url = f"{GEMINI_API_BASE}/{settings.GEMINI_MODEL}:generateContent"

    with respx.mock(assert_all_called=True) as mock_router:
        mock_router.post(url).mock(return_value=httpx.Response(503, text="Service Unavailable"))

        reply = await generate_tutor_reply(
            message="P=100 kW, U=0.4 kV, cos=0.80",
            lang="en",
            topic_module="electrical",
        )

    assert reply.engine_mode == "deterministic"
    assert "125.00 kVA" in reply.content


@pytest.mark.asyncio
async def test_gemini_empty_candidates_falls_back(monkeypatch: pytest.MonkeyPatch) -> None:
    """Empty Gemini candidate payload triggers clean fallback to deterministic engine."""
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "test-gemini-key")
    url = f"{GEMINI_API_BASE}/{settings.GEMINI_MODEL}:generateContent"

    with respx.mock(assert_all_called=True) as mock_router:
        mock_router.post(url).mock(return_value=httpx.Response(200, json={"candidates": []}))

        reply = await generate_tutor_reply(
            message="Explain ISO 50002 audit",
            lang="en",
            topic_module="audit",
        )

    assert reply.engine_mode == "deterministic"
    assert "ISO 50002" in reply.content
