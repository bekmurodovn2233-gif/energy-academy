#!/usr/bin/env python3
"""Ingest the 12 verified open-access energy engineering PDF textbooks into PostgreSQL + pgvector.

Extracts pages, chapter headings, formulas, and tables from each downloaded PDF,
splits content into overlapping semantic chunks, computes 384-dim L2-normalized
pgvector embeddings + PostgreSQL tsvector FTS indexes, and stores everything
idempotently in `research_documents` and `document_chunks`.

Usage:
    python3 scripts/ingest_open_books.py
    python3 scripts/ingest_open_books.py --books-dir open_books --local-embeddings
    python3 scripts/ingest_open_books.py --force --max-pages 50
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import pathlib
import sys
import time
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from sqlalchemy import delete, func, select  # noqa: E402
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine  # noqa: E402

from app.core.config import settings  # noqa: E402
from app.db.open_books_catalog import OPEN_ACCESS_BOOKS_CATALOG  # noqa: E402
from app.models.research import DocumentChunk, ResearchDocument  # noqa: E402
from app.services.embeddings import embed_text, embed_text_local  # noqa: E402
from app.services.pdf_extractor import (  # noqa: E402
    extract_formulas_from_text,
    extract_pdf_file,
)

DOMAIN_TO_CATEGORY: dict[str, str] = {
    "thermal": "thermal_power",
    "solar": "solar_pv",
    "electrical": "electrical_power",
    "audit": "energy_auditing",
    "general": "thermodynamics",
}


def resolve_book_path(book: dict[str, Any], explicit_dir: pathlib.Path | None) -> pathlib.Path | None:
    """Locate a downloaded PDF across explicit dir, backend storage, and root open_books/."""
    filename = book["filename"]
    candidates: list[pathlib.Path] = []
    if explicit_dir is not None:
        candidates.append(explicit_dir / filename)
    candidates.extend(
        [
            ROOT / "backend" / "storage" / "documents" / "open_books" / filename,
            ROOT / "open_books" / filename,
            pathlib.Path("/app/storage/documents/open_books") / filename,
            pathlib.Path("/app/open_books") / filename,
        ]
    )
    for path in candidates:
        if path.exists() and path.is_file() and path.stat().st_size > 1_000:
            return path
    return None


def build_chunks_from_pages(
    pages: list[Any],
    tables_by_page: dict[int, list[dict[str, Any]]],
    *,
    chunk_size: int = 1200,
    chunk_overlap: int = 200,
    max_pages: int = 0,
) -> list[dict[str, Any]]:
    """Group extracted PDF pages into overlapping character-bounded chunks with page & chapter tags."""
    selected_pages = pages[:max_pages] if max_pages > 0 else pages
    chunks: list[dict[str, Any]] = []
    current_chapter: str | None = None
    buffer_text = ""
    buf_page_start: int | None = None
    buf_page_end: int | None = None
    buf_tables: list[dict[str, Any]] = []

    def _flush() -> None:
        nonlocal buffer_text, buf_page_start, buf_page_end, buf_tables
        cleaned = buffer_text.strip()
        if len(cleaned) < 40:
            return
        formulas = [
            {
                "expression": f.raw_text,
                "latex": f.normalized_latex,
                "si_units": f.si_units_detected,
                "page": buf_page_start or 1,
            }
            for f in extract_formulas_from_text(cleaned, page_number=buf_page_start or 1)
        ]
        chunks.append(
            {
                "chapter_title": current_chapter,
                "page_start": buf_page_start,
                "page_end": buf_page_end,
                "content_original": cleaned,
                "formulas": formulas[:12],
                "tables": buf_tables[:4],
            }
        )

    for page in selected_pages:
        page_num = int(getattr(page, "page_number", 1) or 1)
        page_text = (getattr(page, "text", "") or "").strip()
        chapter_heading = getattr(page, "chapter_heading", None)
        if chapter_heading:
            current_chapter = chapter_heading

        if not page_text:
            continue

        paragraphs = [p.strip() for p in page_text.split("\n\n") if p.strip()]
        if not paragraphs:
            paragraphs = [page_text]

        for para in paragraphs:
            if buf_page_start is None:
                buf_page_start = page_num
            buf_page_end = page_num
            if page_num in tables_by_page and not buf_tables:
                buf_tables = list(tables_by_page[page_num])

            candidate = f"{buffer_text}\n\n{para}".strip() if buffer_text else para
            if len(candidate) >= chunk_size and buffer_text:
                _flush()
                tail = buffer_text[-chunk_overlap:] if chunk_overlap > 0 else ""
                buffer_text = f"{tail}\n\n{para}".strip() if tail else para
                buf_page_start = page_num
                buf_page_end = page_num
                buf_tables = list(tables_by_page.get(page_num, []))
            else:
                buffer_text = candidate

    _flush()
    return chunks


async def ingest_single_book(
    session: AsyncSession,
    book: dict[str, Any],
    pdf_path: pathlib.Path,
    *,
    chunk_size: int,
    chunk_overlap: int,
    max_pages: int,
    force: bool,
    local_embeddings: bool,
    dry_run: bool,
) -> dict[str, Any]:
    """Extract, chunk, embed, and upsert one open-access book into PostgreSQL + pgvector."""
    dedup_hash = hashlib.sha256(f"{book['id']}|{book['url']}".encode("utf-8")).hexdigest()

    existing = (
        await session.execute(select(ResearchDocument).where(ResearchDocument.dedup_hash == dedup_hash))
    ).scalar_one_or_none()

    if existing and existing.is_indexed and not force:
        return {"id": book["id"], "status": "skipped_already_indexed", "chunks": len(existing.chunks)}

    extracted = extract_pdf_file(pdf_path)
    tables_by_page: dict[int, list[dict[str, Any]]] = {}
    for tbl in extracted.tables:
        tables_by_page.setdefault(tbl.page_number, []).append(
            {
                "page": tbl.page_number,
                "headers": tbl.headers,
                "rows": [tbl.headers, *tbl.rows] if tbl.headers else tbl.rows,
            }
        )

    raw_chunks = build_chunks_from_pages(
        extracted.pages,
        tables_by_page,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        max_pages=max_pages,
    )

    if dry_run:
        return {
            "id": book["id"],
            "status": "dry_run",
            "pages": len(extracted.pages),
            "chunks": len(raw_chunks),
            "formulas": sum(len(c["formulas"]) for c in raw_chunks),
        }

    chapter_refs = [
        {"chapter": p.chapter_heading, "page": p.page_number}
        for p in extracted.pages
        if p.chapter_heading
    ][:40]

    category = DOMAIN_TO_CATEGORY.get(book.get("domain", "general"), "thermodynamics")

    if existing is None:
        doc = ResearchDocument(
            dedup_hash=dedup_hash,
            category=category,
            original_title=book["title"],
            uzbek_title=book.get("title"),
            authors=[book.get("author", "Open-Access Publisher")],
            publication_year=book.get("year"),
            publisher=book.get("author"),
            language=book.get("language", extracted.detected_language or "en"),
            doi_or_url=book["url"],
            license_info=book.get("license"),
            translation_status="completed",
            verification_status="verified",
            chapter_page_refs=chapter_refs,
            source_provider="open_books_catalog",
            pdf_url=book["url"],
            local_pdf_path=str(pdf_path),
            file_sha256=extracted.file_sha256,
            copyright_mode=book.get("copyright_mode", "full_translation_permitted"),
            credibility_score=0.98,
            validation_score=0.98,
            abstract_original=(extracted.full_text[:1500] if extracted.full_text else book.get("summary_uz")),
            summary_uzbek=book.get("summary_uz"),
            document_type="book",
            is_indexed=False,
        )
        session.add(doc)
        await session.flush()
    else:
        doc = existing
        doc.local_pdf_path = str(pdf_path)
        doc.file_sha256 = extracted.file_sha256
        doc.chapter_page_refs = chapter_refs
        doc.verification_status = "verified"
        await session.execute(delete(DocumentChunk).where(DocumentChunk.document_id == doc.id))

    for idx, ch in enumerate(raw_chunks):
        text_for_embed = f"{book['title']}\n{book.get('summary_uz', '')}\n{ch['content_original']}"
        if local_embeddings:
            vector = embed_text_local(text_for_embed)
        else:
            vector = await embed_text(text_for_embed)

        chunk_row = DocumentChunk(
            document_id=doc.id,
            chunk_index=idx,
            chapter_title=ch["chapter_title"],
            page_start=ch["page_start"],
            page_end=ch["page_end"],
            content_original=ch["content_original"],
            content_uzbek=None,
            formulas=ch["formulas"],
            tables=ch["tables"],
            embedding=vector,
            search_tsv=func.to_tsvector("simple", ch["content_original"][:8000]),
        )
        session.add(chunk_row)

    doc.is_indexed = True
    await session.commit()

    return {
        "id": book["id"],
        "status": "indexed",
        "pages": len(extracted.pages),
        "chunks": len(raw_chunks),
        "formulas": sum(len(c["formulas"]) for c in raw_chunks),
    }


async def run_ingestion(args: argparse.Namespace) -> int:
    started = time.perf_counter()
    explicit_dir = pathlib.Path(args.books_dir).resolve() if args.books_dir else None

    engine = create_async_engine(settings.DATABASE_URL, echo=False)
    session_factory = async_sessionmaker(engine, expire_on_commit=False)

    indexed_count = 0
    skipped_count = 0
    missing_count = 0
    total_chunks = 0

    try:
        async with session_factory() as session:
            for book in OPEN_ACCESS_BOOKS_CATALOG:
                pdf_path = resolve_book_path(book, explicit_dir)
                if pdf_path is None:
                    missing_count += 1
                    print(f"  [MISSING] {book['filename']} — avval `python3 scripts/download_open_books.py` ni bajaring")
                    continue
                try:
                    res = await ingest_single_book(
                        session,
                        book,
                        pdf_path,
                        chunk_size=args.chunk_size,
                        chunk_overlap=args.chunk_overlap,
                        max_pages=args.max_pages,
                        force=args.force,
                        local_embeddings=args.local_embeddings,
                        dry_run=args.dry_run,
                    )
                    status = res["status"]
                    if status == "indexed":
                        indexed_count += 1
                    elif status == "skipped_already_indexed":
                        skipped_count += 1
                    total_chunks += int(res.get("chunks", 0))
                    print(
                        f"  [{status.upper()}] {book['filename']} "
                        f"({res.get('chunks', 0)} chunk, {res.get('formulas', 0)} formula)"
                    )
                except Exception as exc:
                    await session.rollback()
                    print(f"  [ERROR] {book['filename']}: {type(exc).__name__}: {exc}")
    finally:
        await engine.dispose()

    elapsed = time.perf_counter() - started
    print(
        f"\npgvector indekslash yakunlandi ({elapsed:.1f}s): "
        f"{indexed_count} ta yuklandi, {skipped_count} ta avvaldan mavjud, "
        f"{missing_count} ta topilmadi, jami {total_chunks} ta chunk."
    )
    return 0 if missing_count < len(OPEN_ACCESS_BOOKS_CATALOG) else 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Index downloaded open-access energy engineering PDFs into PostgreSQL + pgvector."
    )
    parser.add_argument(
        "--books-dir",
        type=str,
        default=None,
        help="Optional directory containing downloaded PDF files (default: auto-detect).",
    )
    parser.add_argument("--chunk-size", type=int, default=1200, help="Target characters per chunk.")
    parser.add_argument("--chunk-overlap", type=int, default=200, help="Overlap characters between chunks.")
    parser.add_argument(
        "--max-pages",
        type=int,
        default=0,
        help="Optional page cap per PDF for fast dev ingestion (0 = all pages).",
    )
    parser.add_argument("--force", action="store_true", help="Re-index already indexed books.")
    parser.add_argument(
        "--local-embeddings",
        action="store_true",
        help="Use fast deterministic 384-dim local embeddings instead of Gemini API.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Parse and count chunks without writing to PostgreSQL.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    raise SystemExit(asyncio.run(run_ingestion(args)))


if __name__ == "__main__":
    main()
