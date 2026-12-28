"""Idempotent startup seeder for the 12 verified open-access energy textbooks."""

import asyncio
import hashlib
import math
import re

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal
from app.db.open_books_catalog import OPEN_ACCESS_BOOKS_CATALOG
from app.models.research import DocumentChunk, ResearchDocument

_DOMAIN_TO_CATEGORY = {
    "thermal": "thermal_engineering",
    "solar": "solar_pv",
    "electrical": "electrical_power",
    "audit": "energy_audit",
}


def _deterministic_embedding(text: str, dim: int = 384) -> list[float]:
    """Build a normalized 384-dim deterministic bag-of-tokens embedding for pgvector."""
    vec = [0.0] * dim
    tokens = re.findall(r"[a-zA-Z0-9\u0400-\u04FF']{2,}", text.lower())
    if not tokens:
        return vec
    for tok in tokens:
        digest = hashlib.sha256(tok.encode("utf-8")).digest()
        idx = int.from_bytes(digest[:2], "big") % dim
        sign = 1.0 if (digest[2] & 1) == 0 else -1.0
        vec[idx] += sign
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [round(v / norm, 6) for v in vec]


async def seed_open_books(session: AsyncSession) -> dict[str, int]:
    """Insert or update all 12 open-access textbooks into research_documents and document_chunks."""
    created = 0
    updated = 0

    for book in OPEN_ACCESS_BOOKS_CATALOG:
        dedup_hash = hashlib.sha256(f"openbook:{book['id']}".encode("utf-8")).hexdigest()
        category = _DOMAIN_TO_CATEGORY.get(book["domain"], book["domain"])
        existing = (
            await session.execute(
                select(ResearchDocument).where(ResearchDocument.dedup_hash == dedup_hash)
            )
        ).scalar_one_or_none()

        if existing is None:
            doc = ResearchDocument(
                dedup_hash=dedup_hash,
                category=category,
                original_title=book["title"],
                uzbek_title=book["title"],
                authors=[book["author"]],
                publication_year=book["year"],
                publisher=book["author"],
                language=book["language"],
                doi_or_url=book["url"],
                license_info=book["license"],
                translation_status="completed",
                verification_status="verified",
                chapter_page_refs=[{"chapter": "Overview & Core Reference", "pages": "1-20"}],
                source_provider="open_access_catalog",
                pdf_url=book["url"],
                local_pdf_path=book["local_path"],
                copyright_mode=book["copyright_mode"],
                credibility_score=0.98,
                validation_score=0.97,
                abstract_original=book["summary_uz"],
                summary_uzbek=book["summary_uz"],
                document_type="book",
                is_indexed=True,
            )
            session.add(doc)
            await session.flush()

            chunk_text = f"{book['title']}. {book['author']} ({book['year']}). {book['summary_uz']}"
            chunk = DocumentChunk(
                document_id=doc.id,
                chunk_index=0,
                chapter_title="Asosiy mazmun va muhandislik tavsifi",
                page_start=1,
                page_end=20,
                content_original=chunk_text,
                content_uzbek=book["summary_uz"],
                formulas=[],
                tables=[],
                embedding=_deterministic_embedding(chunk_text),
                search_tsv=func.to_tsvector("simple", chunk_text),
            )
            session.add(chunk)
            created += 1
        else:
            existing.summary_uzbek = book["summary_uz"]
            existing.pdf_url = book["url"]
            existing.doi_or_url = book["url"]
            existing.is_indexed = True
            updated += 1

    await session.commit()
    return {"books_created": created, "books_updated": updated}


async def _main() -> None:
    async with AsyncSessionLocal() as session:
        stats = await seed_open_books(session)
    print(f"Open books seed complete: created={stats['books_created']}, updated={stats['books_updated']}")


if __name__ == "__main__":
    asyncio.run(_main())
