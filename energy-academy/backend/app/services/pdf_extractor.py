"""PDF extraction service: pymupdf (fitz) text/chapters, pdfplumber tables, pypdf fallback, formulas & language."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    import pymupdf as fitz
except ImportError:  # pragma: no cover
    fitz = None
import pdfplumber
from pypdf import PdfReader

from app.services.glossary_ru_uz import CANONICAL_SI_UNITS, SI_UNIT_RU_TO_UZ

_CHAPTER_RE = re.compile(
    r"^(?:(?:глава|раздел|chapter|section|bob)\s+\d+[\.\:\-]?\s*.*|\d+(?:\.\d+)?\s+[A-ZА-ЯЁ][^\n]{3,90})$",
    flags=re.IGNORECASE,
)

# Captures LaTeX $...$ / $$...$$ or standalone engineering equations with = and math symbols/variables
_LATEX_FORMULA_RE = re.compile(r"\$\$[^$]+\$\$|\$[^$\n]{3,160}\$")
_EQUATION_LINE_RE = re.compile(
    r"(?P<lhs>[A-Za-zА-Яа-яηΔ∑∫θαβγρλμ][A-Za-zА-Яа-я0-9_^\{\}\(\)·\.\*\-]{0,18})\s*=\s*"
    r"(?P<rhs>[^\n,;]{2,120})"
)

_ALL_SI_UNITS = sorted(
    set(CANONICAL_SI_UNITS) | set(SI_UNIT_RU_TO_UZ.keys()),
    key=len,
    reverse=True,
)


@dataclass
class PageContent:
    page_number: int
    text: str
    chapter_heading: str | None = None


@dataclass
class ExtractedTable:
    page_number: int
    headers: list[str]
    rows: list[list[str]]
    markdown: str


@dataclass
class ExtractedFormula:
    page_number: int
    raw_text: str
    normalized_latex: str
    si_units_detected: list[str] = field(default_factory=list)


@dataclass
class ExtractedPDFResult:
    pages: list[PageContent]
    tables: list[ExtractedTable]
    formulas: list[ExtractedFormula]
    detected_language: str
    file_sha256: str
    full_text: str


def detect_document_language(text: str) -> str:
    """Detect primary language ('ru', 'en', or 'uz') using script ratios and stopwords."""
    if not text or not text.strip():
        return "en"
    cyrillic = len(re.findall(r"[А-Яа-яЁё]", text))
    latin = len(re.findall(r"[A-Za-z]", text))
    if cyrillic > latin * 0.6 and cyrillic >= 10:
        return "ru"

    lower = text.lower()
    uz_words = re.findall(
        r"\b(?:va|uchun|bilan|qozon|issiqlik|energiya|foydali|koeffitsiyent|oshirish|usullari|elektr|quyosh|tizim)\b",
        lower,
    )
    en_words = re.findall(
        r"\b(?:the|and|for|with|boiler|thermal|energy|efficiency|power|steam|heat|system|solar)\b",
        lower,
    )
    if len(uz_words) > len(en_words) or ("o'" in lower or "g'" in lower):
        return "uz"
    return "en"


def detect_si_units(text: str) -> list[str]:
    """Return sorted unique SI units present in the given text."""
    found: list[str] = []
    for unit in _ALL_SI_UNITS:
        if unit == "%":
            if re.search(r"\d\s*%", text):
                found.append("%")
            continue
        if re.search(rf"(?<![A-Za-zА-Яа-я]){re.escape(unit)}(?![A-Za-zА-Яа-я])", text):
            found.append(unit)
    return found


def extract_formulas_from_text(text: str, page_number: int = 1) -> list[ExtractedFormula]:
    """Extract LaTeX and engineering algebraic equations from text."""
    formulas: list[ExtractedFormula] = []
    seen: set[str] = set()

    # 1. Explicit LaTeX blocks
    for match in _LATEX_FORMULA_RE.finditer(text):
        raw = match.group(0).strip()
        if raw not in seen:
            seen.add(raw)
            normalized = raw.strip("$").strip()
            formulas.append(
                ExtractedFormula(
                    page_number=page_number,
                    raw_text=raw,
                    normalized_latex=normalized,
                    si_units_detected=detect_si_units(raw),
                )
            )

    # 2. Algebraic / engineering equations line-by-line
    for line in text.splitlines():
        line_clean = line.strip()
        if not line_clean or "=" not in line_clean:
            continue
        for match in _EQUATION_LINE_RE.finditer(line_clean):
            lhs = match.group("lhs").strip()
            rhs = match.group("rhs").strip()
            # Stop inline equations before trailing Cyrillic/English prose words
            rhs = re.split(r"\s+(?:[А-Яа-яЁё]{2,}|and|where|for|with|at|in|when|from|by)\b", rhs, maxsplit=1)[0].strip()
            rhs = rhs.rstrip(".:;")
            # Filter out prose assignments or URL query params
            if not rhs or "http" in lhs.lower() or "http" in rhs.lower():
                continue
            if not re.search(r"[\d\+\-\*/·×÷\(\)ηΔ∑∫_]", rhs):
                continue
            raw = f"{lhs} = {rhs}"
            if raw not in seen and not any(raw in s for s in seen):
                seen.add(raw)
                normalized = (
                    raw.replace("η", r"\eta")
                    .replace("Δ", r"\Delta")
                    .replace("∑", r"\sum")
                    .replace("·", r" \cdot ")
                )
                formulas.append(
                    ExtractedFormula(
                        page_number=page_number,
                        raw_text=raw,
                        normalized_latex=normalized,
                        si_units_detected=detect_si_units(raw),
                    )
                )

    return formulas


def _table_to_markdown(headers: list[str], rows: list[list[str]]) -> str:
    if not headers:
        return ""
    header_line = "| " + " | ".join(h.replace("\n", " ").strip() for h in headers) + " |"
    sep_line = "| " + " | ".join("---" for _ in headers) + " |"
    body_lines = [
        "| " + " | ".join((cell or "").replace("\n", " ").strip() for cell in row) + " |"
        for row in rows
    ]
    return "\n".join([header_line, sep_line, *body_lines])


def _detect_chapter_heading(page_text: str) -> str | None:
    for line in page_text.splitlines()[:12]:
        stripped = line.strip()
        if not stripped or len(stripped) > 120:
            continue
        if _CHAPTER_RE.match(stripped):
            return stripped
    return None


def extract_pdf(pdf_path: str | Path) -> ExtractedPDFResult:
    """Extract structured pages, chapter headings, tables, formulas, and language from a PDF file."""
    path = Path(pdf_path)
    raw_bytes = path.read_bytes()
    file_sha256 = hashlib.sha256(raw_bytes).hexdigest()

    pages: list[PageContent] = []
    current_chapter: str | None = None

    # Primary text extraction via pymupdf (fitz)
    try:
        with fitz.open(path) as doc:
            for idx, page in enumerate(doc, start=1):
                page_text = page.get_text("text") or ""
                heading = _detect_chapter_heading(page_text)
                if heading:
                    current_chapter = heading
                pages.append(
                    PageContent(
                        page_number=idx,
                        text=page_text.strip(),
                        chapter_heading=current_chapter,
                    )
                )
    except Exception:
        # Fallback via pypdf
        reader = PdfReader(str(path))
        for idx, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""
            heading = _detect_chapter_heading(page_text)
            if heading:
                current_chapter = heading
            pages.append(
                PageContent(
                    page_number=idx,
                    text=page_text.strip(),
                    chapter_heading=current_chapter,
                )
            )

    # Structured table extraction via pdfplumber
    tables: list[ExtractedTable] = []
    try:
        with pdfplumber.open(path) as pdf:
            for idx, page in enumerate(pdf.pages, start=1):
                raw_tables: list[list[list[Any]]] = page.extract_tables() or []
                for tbl in raw_tables:
                    cleaned_rows = [
                        [(cell or "").strip() for cell in row]
                        for row in tbl
                        if row and any((cell or "").strip() for cell in row)
                    ]
                    if len(cleaned_rows) >= 2:
                        headers = cleaned_rows[0]
                        body = cleaned_rows[1:]
                        tables.append(
                            ExtractedTable(
                                page_number=idx,
                                headers=headers,
                                rows=body,
                                markdown=_table_to_markdown(headers, body),
                            )
                        )
    except Exception:
        pass

    formulas: list[ExtractedFormula] = []
    for p in pages:
        formulas.extend(extract_formulas_from_text(p.text, page_number=p.page_number))

    full_text = "\n\n".join(p.text for p in pages if p.text)
    detected_language = detect_document_language(full_text)

    return ExtractedPDFResult(
        pages=pages,
        tables=tables,
        formulas=formulas,
        detected_language=detected_language,
        file_sha256=file_sha256,
        full_text=full_text,
    )
