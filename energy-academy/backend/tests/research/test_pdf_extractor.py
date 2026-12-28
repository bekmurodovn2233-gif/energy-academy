"""Dimension 3 Tests — Real PDF Extraction (pymupdf + pdfplumber), Formulas, SI Units & Legal OA Retrieval."""

from __future__ import annotations

from pathlib import Path

import httpx
import pymupdf
import pytest

from app.agents.retrieval_agent import DocumentRetrievalAgent
from app.agents.verification_agent import VerificationResult
from app.services.pdf_extractor import (
    detect_document_language,
    detect_si_units,
    extract_formulas_from_text,
    extract_pdf,
)
from app.services.research_providers.base import CandidatePublication


def _generate_engineering_pdf(path: Path) -> bytes:
    """Programmatically create a real multi-page engineering PDF with chapters, table, formula & SI units."""
    doc = pymupdf.open()

    # Page 1: Chapter heading, boiler formula, SI units, and a drawn table grid for pdfplumber
    p1 = doc.new_page()
    p1.insert_text(
        (50, 60),
        "Chapter 1. Steam Boiler Thermal Balance",
        fontsize=14,
    )
    p1.insert_text(
        (50, 95),
        "Steam boiler efficiency is calculated via the indirect heat balance method:\n"
        "η_b = 100 - (q_2 + q_3 + q_4 + q_5 + q_6)\n"
        "Operating pressure P = 13.8 MPa, steam enthalpy h = 3420 kJ/kg, temperature 540 °C.",
        fontsize=11,
    )

    # Draw a 2-column, 3-row bordered table so pdfplumber extracts structured headers & rows
    x0, y0, col_w, row_h = 50, 180, 220, 28
    rows = [
        ["Parameter", "Value"],
        ["Steam Pressure", "13.8 MPa"],
        ["Boiler Efficiency", "92.5 %"],
    ]
    for r_idx, row in enumerate(rows):
        y = y0 + r_idx * row_h
        for c_idx, cell in enumerate(row):
            x = x0 + c_idx * col_w
            rect = pymupdf.Rect(x, y, x + col_w, y + row_h)
            p1.draw_rect(rect, color=(0, 0, 0), width=1)
            p1.insert_text((x + 8, y + 18), cell, fontsize=10)

    # Page 2: Chapter 2 with another formula
    p2 = doc.new_page()
    p2.insert_text((50, 60), "Chapter 2. Economizer Heat Recovery", fontsize=14)
    p2.insert_text(
        (50, 95),
        "Heat transfer rate in the economizer is:\n"
        "Q = k * A * ΔT\n"
        "Flue gas temperature drops from 180 °C to 125 °C, saving 12.5 MW.",
        fontsize=11,
    )

    pdf_bytes = doc.tobytes()
    doc.close()
    path.write_bytes(pdf_bytes)
    return pdf_bytes


def test_real_multipage_pdf_extraction_chapters_tables_formulas_sha256(tmp_path: Path) -> None:
    pdf_path = tmp_path / "boiler_test.pdf"
    _generate_engineering_pdf(pdf_path)

    extracted = extract_pdf(pdf_path)

    assert len(extracted.pages) == 2
    assert extracted.file_sha256 and len(extracted.file_sha256) == 64
    assert extracted.detected_language == "en"
    assert extracted.pages[0].chapter_heading and "Chapter 1" in extracted.pages[0].chapter_heading
    assert extracted.pages[1].chapter_heading and "Chapter 2" in extracted.pages[1].chapter_heading

    # Formulas extracted
    formula_raws = [f.raw_text for f in extracted.formulas]
    assert any("100 - (q_2 + q_3 + q_4 + q_5 + q_6)" in f for f in formula_raws)

    # Tables extracted by pdfplumber
    assert len(extracted.tables) >= 1
    assert "Steam Pressure" in extracted.tables[0].markdown
    assert "13.8 MPa" in extracted.tables[0].markdown

    # SI units detected
    units = detect_si_units(extracted.full_text)
    for expected in ("MPa", "kJ/kg", "°C", "MW"):
        assert expected in units


def test_language_detection_and_inline_formula_trimming() -> None:
    assert detect_document_language("Повышение КПД парового котла за счет утилизации тепла дымовых газов") == "ru"
    assert detect_document_language("Bug' qozonining foydali ish koeffitsiyentini oshirish usullari") == "uz"
    assert detect_document_language("Thermal efficiency of industrial steam boilers and turbines") == "en"

    # Inline formula should not swallow trailing Russian prose
    inline = "Термический КПД равен η = 1 - T_2/T_1 при давлении 13 МПа и температуре 540 °C."
    formulas = extract_formulas_from_text(inline)
    assert any("1 - T_2/T_1" in f.raw_text for f in formulas)
    assert all("при давлении" not in f.raw_text for f in formulas)


@pytest.mark.asyncio
async def test_retrieval_agent_oa_pdf_download_html_rejection_and_excerpt_block(tmp_path: Path) -> None:
    sample_pdf_bytes = _generate_engineering_pdf(tmp_path / "source.pdf")

    def handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        if url.endswith("/good.pdf"):
            return httpx.Response(200, content=sample_pdf_bytes, headers={"content-type": "application/pdf"})
        if url.endswith("/paywall.pdf"):
            return httpx.Response(200, text="<html><body>Login required</body></html>", headers={"content-type": "text/html"})
        return httpx.Response(404)

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        agent = DocumentRetrievalAgent(storage_dir=tmp_path / "store", client=client)

        # 1. Legal OA PDF download & extraction succeeds
        cand_oa = CandidatePublication(
            original_title="Steam Boiler Thermal Balance",
            authors=["Author A"],
            publication_year=2024,
            publisher="Open Journal",
            language="en",
            doi="10.1000/oa.pdf",
            doi_or_url="https://doi.org/10.1000/oa.pdf",
            license_info="cc-by",
            is_oa=True,
            pdf_url="https://repo.example.org/good.pdf",
            abstract_original="Abstract text.",
            source_provider="openalex",
        )
        ver_oa = VerificationResult(
            candidate=cand_oa,
            dedup_hash="h1",
            doi_verified=True,
            credibility_score=0.9,
            verification_status="verified",
            copyright_mode="full_translation_permitted",
            license_normalized="cc-by",
            needs_human_approval=False,
        )
        ext_oa = await agent.retrieve_and_extract(ver_oa)
        assert ext_oa.retrieved_from_pdf is True
        assert ext_oa.local_pdf_path is not None
        assert ext_oa.file_sha256 is not None
        assert len(ext_oa.pages) == 2
        assert len(ext_oa.chapter_page_refs) == 2

        # 2. HTML landing page masquerading as PDF is rejected safely -> falls back to abstract
        cand_html = CandidatePublication(
            **{**cand_oa.__dict__, "pdf_url": "https://repo.example.org/paywall.pdf"}
        )
        ver_html = VerificationResult(**{**ver_oa.__dict__, "candidate": cand_html})
        ext_html = await agent.retrieve_and_extract(ver_html)
        assert ext_html.retrieved_from_pdf is False
        assert "Abstract text." in ext_html.full_text

        # 3. Strict excerpt_only block NEVER downloads the PDF even if pdf_url is present
        ver_copyright = VerificationResult(
            candidate=cand_oa,
            dedup_hash="h2",
            doi_verified=True,
            credibility_score=0.9,
            verification_status="verified",
            copyright_mode="excerpt_only",
            license_normalized="all-rights-reserved",
            needs_human_approval=False,
        )
        ext_copy = await agent.retrieve_and_extract(ver_copyright)
        assert ext_copy.retrieved_from_pdf is False
        assert ext_copy.local_pdf_path is None
