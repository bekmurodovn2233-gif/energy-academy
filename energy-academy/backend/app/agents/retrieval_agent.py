"""AGENT 3 — Document Retrieval Agent: Legal OA PDF download, structured extraction & excerpt-only guard."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from pathlib import Path

import httpx

from app.agents.verification_agent import VerificationResult
from app.services.pdf_extractor import (
    ExtractedFormula,
    ExtractedTable,
    PageContent,
    detect_document_language,
    extract_formulas_from_text,
    extract_pdf,
)
from app.services.research_providers.base import USER_AGENT

MAX_PDF_BYTES = 25 * 1024 * 1024  # 25 MB hard cap
EXCERPT_WORD_LIMIT = 250


@dataclass
class ExtractedDocument:
    """Structured output of Agent 3 ready for translation, validation, and KB indexing."""

    verification: VerificationResult
    pages: list[PageContent] = field(default_factory=list)
    tables: list[ExtractedTable] = field(default_factory=list)
    formulas: list[ExtractedFormula] = field(default_factory=list)
    detected_language: str = "ru"
    local_pdf_path: str | None = None
    file_sha256: str | None = None
    full_text: str = ""
    retrieved_from_pdf: bool = False
    chapter_page_refs: list[dict[str, object]] = field(default_factory=list)


def _truncate_excerpt(text: str, max_words: int = EXCERPT_WORD_LIMIT) -> str:
    words = text.split()
    if len(words) <= max_words:
        return text.strip()
    return " ".join(words[:max_words]).strip() + "..."


def _build_chapter_page_refs(pages: list[PageContent]) -> list[dict[str, object]]:
    refs: list[dict[str, object]] = []
    if not pages:
        return refs
    current_title = pages[0].chapter_heading or "Main Section"
    start_page = pages[0].page_number
    last_page = pages[0].page_number
    for page in pages[1:]:
        title = page.chapter_heading or current_title
        if title != current_title:
            refs.append({"chapter": current_title, "page_start": start_page, "page_end": last_page})
            current_title = title
            start_page = page.page_number
        last_page = page.page_number
    refs.append({"chapter": current_title, "page_start": start_page, "page_end": last_page})
    return refs


class DocumentRetrievalAgent:
    """AGENT 3: Downloads legally accessible OA PDFs and extracts text, tables, formulas, and language."""

    agent_name = "retrieval_agent"

    def __init__(
        self,
        *,
        storage_dir: str | Path = "storage/documents",
        client: httpx.AsyncClient | None = None,
        timeout: float = 20.0,
    ) -> None:
        self.storage_dir = Path(storage_dir)
        self._external_client = client
        self.timeout = timeout

    async def _download_pdf(self, pdf_url: str) -> tuple[Path, str] | None:
        """Stream-download a legal OA PDF with Content-Type and 25 MB size enforcement."""
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        owns_client = self._external_client is None
        client = self._external_client or httpx.AsyncClient(timeout=self.timeout, follow_redirects=True)
        try:
            async with client.stream(
                "GET",
                pdf_url,
                headers={"User-Agent": USER_AGENT, "Accept": "application/pdf"},
            ) as resp:
                if resp.status_code != 200:
                    return None
                content_type = (resp.headers.get("content-type") or "").lower()
                chunks: list[bytes] = []
                total_bytes = 0
                async for chunk in resp.aiter_bytes(chunk_size=65536):
                    total_bytes += len(chunk)
                    if total_bytes > MAX_PDF_BYTES:
                        return None
                    chunks.append(chunk)

                raw = b"".join(chunks)
                # Verify either Content-Type is PDF or magic header starts with %PDF-
                if "pdf" not in content_type and not raw.startswith(b"%PDF-"):
                    return None
                if not raw.startswith(b"%PDF-"):
                    return None

                sha = hashlib.sha256(raw).hexdigest()
                out_path = self.storage_dir / f"{sha}.pdf"
                if not out_path.exists():
                    out_path.write_bytes(raw)
                return out_path, sha
        except Exception:
            return None
        finally:
            if owns_client:
                await client.aclose()

    async def retrieve_and_extract(
        self,
        verification: VerificationResult,
        *,
        local_pdf_override: Path | None = None,
    ) -> ExtractedDocument:
        """Retrieve permitted OA PDF and extract content, or build metadata/excerpt-only package."""
        cand = verification.candidate

        # STRICT COPYRIGHT GUARD: excerpt_only NEVER downloads unauthorized full PDF
        if verification.copyright_mode == "excerpt_only":
            excerpt_source = cand.abstract_original or cand.original_title
            excerpt = _truncate_excerpt(excerpt_source, EXCERPT_WORD_LIMIT)
            lang = detect_document_language(f"{cand.original_title} {excerpt}")
            formulas = extract_formulas_from_text(excerpt, page_number=1)
            page = PageContent(page_number=1, text=excerpt, chapter_heading="Metadata & Permitted Excerpt")
            return ExtractedDocument(
                verification=verification,
                pages=[page],
                tables=[],
                formulas=formulas,
                detected_language=lang,
                local_pdf_path=None,
                file_sha256=None,
                full_text=excerpt,
                retrieved_from_pdf=False,
                chapter_page_refs=[{"chapter": "Metadata & Permitted Excerpt", "page_start": 1, "page_end": 1}],
            )

        # Permitted OA path: attempt local override or legal OA PDF download
        pdf_path: Path | None = local_pdf_override
        file_sha: str | None = None

        if pdf_path is None and cand.is_oa and cand.pdf_url:
            downloaded = await self._download_pdf(cand.pdf_url)
            if downloaded is not None:
                pdf_path, file_sha = downloaded

        if pdf_path is not None and pdf_path.exists():
            pdf_res = extract_pdf(pdf_path)
            return ExtractedDocument(
                verification=verification,
                pages=pdf_res.pages,
                tables=pdf_res.tables,
                formulas=pdf_res.formulas,
                detected_language=pdf_res.detected_language,
                local_pdf_path=str(pdf_path),
                file_sha256=file_sha or pdf_res.file_sha256,
                full_text=pdf_res.full_text,
                retrieved_from_pdf=True,
                chapter_page_refs=_build_chapter_page_refs(pdf_res.pages),
            )

        # Fallback to verified abstract + metadata if OA PDF server returned HTML/timeout
        fallback_text = (cand.abstract_original or cand.original_title).strip()
        lang = detect_document_language(f"{cand.original_title} {fallback_text}")
        formulas = extract_formulas_from_text(fallback_text, page_number=1)
        page = PageContent(page_number=1, text=fallback_text, chapter_heading="Abstract & Summary")
        return ExtractedDocument(
            verification=verification,
            pages=[page],
            tables=[],
            formulas=formulas,
            detected_language=lang,
            local_pdf_path=None,
            file_sha256=None,
            full_text=fallback_text,
            retrieved_from_pdf=False,
            chapter_page_refs=[{"chapter": "Abstract & Summary", "page_start": 1, "page_end": 1}],
        )
