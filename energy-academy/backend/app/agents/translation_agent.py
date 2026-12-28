"""AGENT 4 — Russian-Uzbek Engineering Translation Agent with formula/SI/table locking & copyright guard."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

import httpx

from app.agents.retrieval_agent import ExtractedDocument
from app.core.config import settings
from app.services.glossary_ru_uz import (
    CANONICAL_SI_UNITS,
    translate_ru_to_uz_deterministic,
)
from app.services.pdf_extractor import extract_formulas_from_text

GEMINI_GENERATE_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

_MD_TABLE_BLOCK_RE = re.compile(r"(?:^\|.*\|\s*$\n?){2,}", flags=re.MULTILINE)
_CANONICAL_UNITS_SORTED = sorted(
    [u for u in CANONICAL_SI_UNITS if u != "%"], key=len, reverse=True
)


@dataclass
class TranslationResult:
    """Output of Agent 4 containing Uzbek translation, locked formulas, bilingual terms, and status."""

    source_lang: str
    target_lang: str
    uzbek_title: str
    translated_text: str
    translation_status: str  # translated | excerpt_only | skipped | pending_approval
    engine_used: str  # gemini | glossary_engine
    preserved_formulas: list[str] = field(default_factory=list)
    terminology_pairs: list[dict[str, str]] = field(default_factory=list)
    copyright_notice: str | None = None


def _lock_technical_tokens(text: str) -> tuple[str, dict[str, str], list[str]]:
    """Lock Markdown tables, mathematical formulas, and Latin SI units behind immutable placeholders."""
    locked: dict[str, str] = {}
    preserved_formulas: list[str] = []
    working = text

    # 1. Lock Markdown tables first
    table_idx = 0

    def _replace_table(match: re.Match[str]) -> str:
        nonlocal table_idx
        token = f"[[TABLE_{table_idx}]]"
        locked[token] = match.group(0)
        table_idx += 1
        return token

    working = _MD_TABLE_BLOCK_RE.sub(_replace_table, working)

    # 2. Lock mathematical formulas (longest first to prevent partial overlaps)
    extracted = extract_formulas_from_text(working)
    formulas_sorted = sorted({f.raw_text for f in extracted}, key=len, reverse=True)
    for idx, raw_formula in enumerate(formulas_sorted):
        if raw_formula in working:
            token = f"[[FORMULA_{idx}]]"
            locked[token] = raw_formula
            preserved_formulas.append(raw_formula)
            working = working.replace(raw_formula, token)

    # 3. Lock existing Latin SI units attached to numbers (e.g., '13.8 MPa', '540 °C', '3200 kJ/kg')
    unit_idx = 0
    for unit in _CANONICAL_UNITS_SORTED:
        pat = re.compile(rf"(\b\d+(?:[\.,]\d+)?\s*{re.escape(unit)})(?![A-Za-zА-Яа-я])")

        def _replace_unit(match: re.Match[str]) -> str:
            nonlocal unit_idx
            token = f"[[UNIT_{unit_idx}]]"
            locked[token] = match.group(1)
            unit_idx += 1
            return token

        working = pat.sub(_replace_unit, working)

    return working, locked, preserved_formulas


def _restore_technical_tokens(text: str, locked: dict[str, str]) -> str:
    """Restore all locked placeholders verbatim in reverse order (units -> formulas -> tables)."""
    restored = text
    for token in sorted(locked.keys(), key=len, reverse=True):
        restored = restored.replace(token, locked[token])
    return restored


class RussianUzbekTranslationAgent:
    """AGENT 4: Translates Russian engineering literature into professional Uzbek with strict guards."""

    agent_name = "translation_agent"

    def __init__(self, *, client: httpx.AsyncClient | None = None) -> None:
        self._external_client = client

    async def _translate_via_gemini(self, locked_text: str) -> str | None:
        api_key = settings.GEMINI_API_KEY.strip()
        if not api_key:
            return None

        prompt = (
            "You are an expert Russian-to-Uzbek (Latin script) energy engineering translator.\n"
            "Rules:\n"
            "1. Preserve scientific accuracy and engineering terminology.\n"
            "2. Keep all placeholders like [[FORMULA_0]], [[UNIT_0]], [[TABLE_0]] EXACTLY unchanged.\n"
            "3. Include original Russian technical terms in parentheses on first occurrence, e.g., "
            "foydali ish koeffitsiyenti — FIK (КПД).\n"
            "4. Never invent numbers, formulas, or facts.\n\n"
            f"Text to translate:\n{locked_text}"
        )
        url = GEMINI_GENERATE_URL.format(model=settings.GEMINI_MODEL)
        owns_client = self._external_client is None
        client = self._external_client or httpx.AsyncClient(timeout=25.0)
        try:
            resp = await client.post(
                url,
                params={"key": api_key},
                json={"contents": [{"parts": [{"text": prompt}]}]},
            )
            resp.raise_for_status()
            data = resp.json()
            candidates = data.get("candidates") or []
            if candidates:
                parts = (candidates[0].get("content") or {}).get("parts") or []
                if parts and parts[0].get("text"):
                    return str(parts[0]["text"]).strip()
        except Exception:
            return None
        finally:
            if owns_client:
                await client.aclose()
        return None

    async def translate_text(
        self,
        text: str,
        *,
        source_lang: str = "ru",
        include_bilingual: bool = True,
    ) -> TranslationResult:
        """Translate a Russian engineering text snippet into Uzbek, preserving formulas/SI/tables."""
        locked_text, locked_map, preserved_formulas = _lock_technical_tokens(text)

        engine_used = "glossary_engine"
        gemini_out = await self._translate_via_gemini(locked_text)
        _, term_pairs = translate_ru_to_uz_deterministic(locked_text, include_bilingual=include_bilingual)

        if gemini_out:
            # Verify Gemini preserved all placeholders; otherwise fall back to deterministic engine
            if all(tok in gemini_out for tok in locked_map):
                translated_locked = gemini_out
                engine_used = "gemini"
            else:
                translated_locked, term_pairs = translate_ru_to_uz_deterministic(
                    locked_text, include_bilingual=include_bilingual
                )
        else:
            translated_locked, term_pairs = translate_ru_to_uz_deterministic(
                locked_text, include_bilingual=include_bilingual
            )

        restored = _restore_technical_tokens(translated_locked, locked_map)
        uz_title = restored.splitlines()[0][:200] if restored else ""

        return TranslationResult(
            source_lang=source_lang,
            target_lang="uz",
            uzbek_title=uz_title,
            translated_text=restored,
            translation_status="translated",
            engine_used=engine_used,
            preserved_formulas=preserved_formulas,
            terminology_pairs=term_pairs,
        )

    async def translate(
        self,
        extracted: ExtractedDocument,
        *,
        copyright_mode: str | None = None,
    ) -> TranslationResult:
        """Translate an extracted document while strictly enforcing 3-tier copyright permissions."""
        mode = copyright_mode or extracted.verification.copyright_mode
        cand = extracted.verification.candidate
        title_tr, title_terms = translate_ru_to_uz_deterministic(
            cand.original_title, include_bilingual=False
        )

        # STRICT COPYRIGHT GUARD: Never translate full copyrighted books/articles
        if mode == "excerpt_only":
            excerpt_snippet = " ".join(extracted.full_text.split()[:150])
            notice = (
                "Mualliflik huquqi bilan himoyalangan manba: to'liq tarjima taqiqlangan. "
                "Faqat bibliografik ma'lumotlar, ruxsat etilgan qisqa parcha va asl manba havolasi taqdim etiladi."
            )
            summary_body = (
                f"**{title_tr}** ({cand.original_title})\n"
                f"Mualliflar: {', '.join(cand.authors) if cand.authors else 'Noma`lum'} ({cand.publication_year or 'n/a'}).\n"
                f"Manba havolasi: {cand.doi_or_url}\n"
                f"Ruxsat etilgan parcha (asl tilda): {excerpt_snippet}"
            )
            return TranslationResult(
                source_lang=extracted.detected_language,
                target_lang="uz",
                uzbek_title=title_tr,
                translated_text=summary_body,
                translation_status="excerpt_only",
                engine_used="glossary_engine",
                preserved_formulas=[f.raw_text for f in extracted.formulas],
                terminology_pairs=title_terms,
                copyright_notice=notice,
            )

        # Human approval required before full translation of unspecified-license OA material
        if mode == "needs_human_review":
            return TranslationResult(
                source_lang=extracted.detected_language,
                target_lang="uz",
                uzbek_title=title_tr,
                translated_text=(
                    f"{title_tr} — litsenziya aniqlashtirilishi kutilmoqda. "
                    f"Asl qisqa mazmun: {' '.join(extracted.full_text.split()[:120])}"
                ),
                translation_status="pending_approval",
                engine_used="glossary_engine",
                preserved_formulas=[f.raw_text for f in extracted.formulas],
                terminology_pairs=title_terms,
                copyright_notice="Inson (admin) tasdig'i talab etiladi.",
            )

        # Eligible full translation
        res = await self.translate_text(
            extracted.full_text or cand.original_title,
            source_lang=extracted.detected_language,
            include_bilingual=True,
        )
        res.uzbek_title = title_tr
        return res
