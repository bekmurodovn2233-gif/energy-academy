"""Crossref API connector for scientific literature discovery and DOI bibliographic verification."""

from __future__ import annotations

import re
import time
from typing import Any

import httpx

from app.services.research_providers.base import (
    BaseProvider,
    CandidatePublication,
    ProviderSearchResult,
    global_rate_limit_tracker,
    normalize_doi,
)

CROSSREF_WORKS_URL = "https://api.crossref.org/works"


def _strip_jats_tags(text: str | None) -> str | None:
    if not text:
        return None
    cleaned = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", cleaned).strip() or None


def _extract_year(item: dict[str, Any]) -> int | None:
    for key in ("published-print", "published-online", "issued", "created"):
        parts = (item.get(key) or {}).get("date-parts")
        if parts and isinstance(parts, list) and parts[0]:
            try:
                return int(parts[0][0])
            except (TypeError, ValueError):
                continue
    return None


def _extract_license(item: dict[str, Any]) -> str | None:
    licenses = item.get("license") or []
    for lic in licenses:
        url = (lic.get("URL") or "").lower()
        if "creativecommons.org/licenses/by-sa" in url:
            return "cc-by-sa"
        if "creativecommons.org/licenses/by-nc-nd" in url:
            return "cc-by-nc-nd"
        if "creativecommons.org/licenses/by-nd" in url:
            return "cc-by-nd"
        if "creativecommons.org/licenses/by" in url:
            return "cc-by"
        if "creativecommons.org/publicdomain/zero" in url:
            return "cc0"
        if url:
            return url[:120]
    return None


def _map_crossref_type(cr_type: str | None) -> str:
    t = (cr_type or "").lower()
    if "book" in t or "monograph" in t:
        return "book"
    if "dissertation" in t:
        return "thesis"
    if "report" in t:
        return "report"
    return "paper"


class CrossrefProvider(BaseProvider):
    """Real Crossref API connector supporting literature search and live DOI verification."""

    provider_name = "crossref"

    def __init__(self, *, client: httpx.AsyncClient | None = None) -> None:
        super().__init__(client=client, rate_per_second=5.0, timeout=12.0)

    async def search(
        self,
        query: str,
        *,
        language: str | None = None,
        limit: int = 5,
    ) -> ProviderSearchResult:
        start = time.monotonic()
        params: dict[str, Any] = {
            "query": query,
            "rows": max(1, min(limit, 20)),
        }
        try:
            resp = await self._request_with_retry(CROSSREF_WORKS_URL, params=params)
            latency_ms = int((time.monotonic() - start) * 1000)

            if resp.status_code == 429:
                global_rate_limit_tracker.record(
                    self.provider_name, status="rate_limited", latency_ms=latency_ms
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="rate_limited",
                    latency_ms=latency_ms,
                    error_message="Crossref rate limited (HTTP 429)",
                )

            if resp.status_code != 200:
                global_rate_limit_tracker.record(
                    self.provider_name, status="error", latency_ms=latency_ms, error=f"HTTP {resp.status_code}"
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="error",
                    latency_ms=latency_ms,
                    error_message=f"Crossref HTTP {resp.status_code}",
                )

            msg = resp.json().get("message") or {}
            raw_items = msg.get("items") or []
            total = int(msg.get("total-results") or len(raw_items))
            items: list[CandidatePublication] = []

            for rank, item in enumerate(raw_items):
                titles = item.get("title") or []
                title = titles[0].strip() if titles else ""
                if not title:
                    continue

                authors = []
                for a in item.get("author") or []:
                    full = f"{a.get('given', '')} {a.get('family', '')}".strip()
                    if full:
                        authors.append(full)

                doi = normalize_doi(item.get("DOI"))
                url = item.get("URL") or (f"https://doi.org/{doi}" if doi else "https://crossref.org")
                license_info = _extract_license(item)
                pdf_url = None
                for link in item.get("link") or []:
                    if "pdf" in (link.get("content-type") or "").lower():
                        pdf_url = link.get("URL")
                        break
                is_oa = bool(
                    license_info
                    and any(k in license_info.lower() for k in ("cc-by", "cc0", "public-domain"))
                )
                lang = (item.get("language") or language or "en").lower()

                items.append(
                    CandidatePublication(
                        original_title=title,
                        authors=authors,
                        publication_year=_extract_year(item),
                        publisher=item.get("publisher"),
                        language=lang,
                        doi=doi,
                        doi_or_url=url,
                        license_info=license_info,
                        is_oa=is_oa,
                        pdf_url=pdf_url,
                        abstract_original=_strip_jats_tags(item.get("abstract")),
                        source_provider=self.provider_name,
                        document_type=_map_crossref_type(item.get("type")),
                        citations_count=int(item.get("is-referenced-by-count") or 0),
                        relevance_score=max(0.2, 0.95 - rank * 0.08),
                    )
                )

            global_rate_limit_tracker.record(self.provider_name, status="ok", latency_ms=latency_ms)
            return ProviderSearchResult(
                provider=self.provider_name,
                status="ok",
                items=items,
                total_available=total,
                latency_ms=latency_ms,
            )
        except Exception as exc:
            latency_ms = int((time.monotonic() - start) * 1000)
            global_rate_limit_tracker.record(
                self.provider_name, status="error", latency_ms=latency_ms, error=str(exc)
            )
            return ProviderSearchResult(
                provider=self.provider_name,
                status="error",
                latency_ms=latency_ms,
                error_message=str(exc),
            )

    async def verify_doi(self, doi: str) -> dict[str, Any] | None:
        """Verify a DOI live against Crossref `/works/{doi}` and return metadata if valid."""
        norm = normalize_doi(doi)
        if not norm:
            return None
        try:
            resp = await self._request_with_retry(f"{CROSSREF_WORKS_URL}/{norm}")
            if resp.status_code != 200:
                return None
            msg = resp.json().get("message") or {}
            titles = msg.get("title") or []
            return {
                "doi": norm,
                "verified": True,
                "title": titles[0] if titles else None,
                "publisher": msg.get("publisher"),
                "publication_year": _extract_year(msg),
                "license_info": _extract_license(msg),
                "type": msg.get("type"),
                "is_peer_reviewed": (msg.get("type") or "") in ("journal-article", "proceedings-article"),
            }
        except Exception:
            return None
