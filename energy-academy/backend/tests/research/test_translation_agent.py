"""Dimension 4 Tests — RU->UZ Engineering Translation Consistency, Non-Nested Bilingual Terms & Copyright Guard."""

from __future__ import annotations

from unittest.mock import patch

import httpx
import pytest

from app.agents.retrieval_agent import ExtractedDocument
from app.agents.translation_agent import RussianUzbekTranslationAgent
from app.agents.verification_agent import VerificationResult
from app.services.glossary_ru_uz import translate_ru_to_uz_deterministic
from app.services.pdf_extractor import PageContent
from app.services.research_providers.base import CandidatePublication


def test_deterministic_translation_no_nested_parentheses_bugfix() -> None:
    """Verify Bugfix #1: long Russian phrases with bilingual originals are NEVER re-matched inside parentheses."""
    text = (
        "Повышение КПД парового котла достигается за счет снижения потерь тепла с уходящими газами. "
        "Второй абзац: паровой котел и экономайзер работают при давлении 13 МПа и температуре 540 °С."
    )
    translated, pairs = translate_ru_to_uz_deterministic(text, include_bilingual=True)

    # Must NOT have nested parentheses like "(Повышение foydali ish ... (КПД) ...)"
    assert "((" not in translated
    depth = 0
    max_depth = 0
    for ch in translated:
        if ch == "(":
            depth += 1
            max_depth = max(max_depth, depth)
        elif ch == ")":
            depth -= 1
    assert max_depth <= 1, f"Nested parentheses detected in translation: {translated}"
    assert depth == 0, f"Unbalanced parentheses in translation: {translated}"

    # Verify Uzbek terms & SI units converted cleanly
    assert "Bug' qozonining foydali ish koeffitsiyentini oshirish (Повышение КПД парового котла)" in translated
    assert "13 MPa" in translated
    assert "540 °C" in translated
    assert len(pairs) >= 3


@pytest.mark.asyncio
async def test_translation_agent_preserves_formulas_si_units_and_markdown_tables() -> None:
    src = (
        "Термический КПД рассчитывается по формуле η = 1 - T_2/T_1 при давлении 13 MPa, "
        "мощности 250 kW, энтальпии 3450 kJ/kg, температуре 540 °C и выбросах CO2.\n\n"
        "| Параметр | Значение |\n"
        "| --- | --- |\n"
        "| Давление | 13 MPa |\n"
        "| Температура | 540 °C |\n"
    )
    agent = RussianUzbekTranslationAgent()
    with patch("app.agents.translation_agent.settings.GEMINI_API_KEY", ""):
        res = await agent.translate_text(src, source_lang="ru", include_bilingual=True)

    assert res.translation_status == "translated"
    assert res.engine_used == "glossary_engine"
    for tok in ("T_2/T_1", "13", "250", "3450", "540", "°C", "CO2", "MPa", "kW", "kJ/kg"):
        assert tok in res.translated_text, f"Missing preserved token {tok} in: {res.translated_text}"
    assert "| Параметр | Значение |" in res.translated_text
    assert "| Давление | 13 MPa |" in res.translated_text


@pytest.mark.asyncio
async def test_translation_agent_copyright_excerpt_only_and_needs_human_review() -> None:
    cand = CandidatePublication(
        original_title="Паровые котлы электростанций",
        authors=["Резников М.И."],
        publication_year=2020,
        publisher="Энергоатомиздат",
        language="ru",
        doi=None,
        doi_or_url="https://publisher.example.org/book",
        license_info="all-rights-reserved",
        is_oa=False,
        pdf_url=None,
        abstract_original="Полный текст учебника по паровым котлам. " * 60,
        source_provider="crossref",
        document_type="book",
    )
    ver_copy = VerificationResult(
        candidate=cand,
        dedup_hash="copy1",
        doi_verified=False,
        credibility_score=0.85,
        verification_status="verified",
        copyright_mode="excerpt_only",
        license_normalized="all-rights-reserved",
        needs_human_approval=False,
    )
    ext = ExtractedDocument(
        verification=ver_copy,
        pages=[PageContent(page_number=1, text=cand.abstract_original or "")],
        detected_language="ru",
        full_text=cand.abstract_original or "",
    )

    agent = RussianUzbekTranslationAgent()
    res_copy = await agent.translate(ext, copyright_mode="excerpt_only")
    assert res_copy.translation_status == "excerpt_only"
    assert res_copy.copyright_notice is not None
    assert "taqiqlangan" in res_copy.copyright_notice.lower()
    # Must NOT translate full 300+ word copyrighted text
    assert len(res_copy.translated_text) < len(ext.full_text)

    res_review = await agent.translate(ext, copyright_mode="needs_human_review")
    assert res_review.translation_status == "pending_approval"
    assert res_review.copyright_notice is not None


@pytest.mark.asyncio
async def test_translation_agent_gemini_path_and_broken_placeholder_fallback() -> None:
    calls = {"count": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["count"] += 1
        if calls["count"] == 1:
            # Valid Gemini response preserving [[FORMULA_0]]
            return httpx.Response(
                200,
                json={
                    "candidates": [
                        {
                            "content": {
                                "parts": [
                                    {
                                        "text": "Bug' qozoni FIK (КПД) formulasi: [[FORMULA_0]]"
                                    }
                                ]
                            }
                        }
                    ]
                },
            )
        # Broken Gemini response that drops [[FORMULA_0]] -> MUST fall back to deterministic engine
        return httpx.Response(
            200,
            json={"candidates": [{"content": {"parts": [{"text": "Formula dropped"}]}}]},
        )

    src = "КПД парового котла: η = 1 - T_2/T_1"
    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        agent = RussianUzbekTranslationAgent(client=client)
        with patch("app.agents.translation_agent.settings.GEMINI_API_KEY", "fake-gemini-key"):
            res_ok = await agent.translate_text(src, source_lang="ru")
            assert res_ok.engine_used == "gemini"
            assert "η = 1 - T_2/T_1" in res_ok.translated_text

            res_fb = await agent.translate_text(src, source_lang="ru")
            assert res_fb.engine_used == "glossary_engine"
            assert "η = 1 - T_2/T_1" in res_fb.translated_text
