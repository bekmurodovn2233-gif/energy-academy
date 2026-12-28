"""Semantic Scholar Graph API connector with optional x-api-key and graceful HTTP 429 handling."""

from __future__ import annotations

import time
from typing import Any

import httpx

from app.core.config import settings
from app.services.research_providers.base import (
    BaseProvider,
    CandidatePublication,
    ProviderSearchResult,
    global_rate_limit_tracker,
    normalize_doi,
)

S2_SEARCH_URL = "https://api.semanticscholar.org/graph/v1/paper/search"
S2_FIELDS = "title,authors,year,venue,abstract,isOpenAccess,openAccessPdf,externalIds,citationCount,url"


class SemanticScholarProvider(BaseProvider):
    """Real Semantic Scholar Graph API connector with exponential backoff on HTTP 429."""

    provider_name = "semantic_scholar"

    def __init__(self, *, client: httpx.AsyncClient | None = None) -> None:
        super().__init__(client=client, rate_per_second=1.0, timeout=12.0)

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
            "limit": max(1, min(limit, 20)),
            "fields": S2_FIELDS,
        }
        headers: dict[str, str] = {}
        api_key = settings.SEMANTIC_SCHOLAR_API_KEY.strip()
        if api_key:
            headers["x-api-key"] = api_key

        try:
            resp = await self._request_with_retry(S2_SEARCH_URL, params=params, headers=headers)
            latency_ms = int((time.monotonic() - start) * 1000)

            if resp.status_code == 429:
                retry_after = float(resp.headers.get("Retry-After", "60") or 60)
                global_rate_limit_tracker.record(
                    self.provider_name,
                    status="rate_limited",
                    latency_ms=latency_ms,
                    retry_after_s=retry_after,
                    error="HTTP 429 Too Many Requests",
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="rate_limited",
                    latency_ms=latency_ms,
                    error_message="Semantic Scholar rate limited (HTTP 429); set SEMANTIC_SCHOLAR_API_KEY for dedicated quota",
                )

            if resp.status_code != 200:
                global_rate_limit_tracker.record(
                    self.provider_name,
                    status="error",
                    latency_ms=latency_ms,
                    error=f"HTTP {resp.status_code}",
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="error",
                    latency_ms=latency_ms,
                    error_message=f"Semantic Scholar HTTP {resp.status_code}",
                )

            payload = resp.json()
            raw_items = payload.get("data") or []
            total = int(payload.get("total") or len(raw_items))
            items: list[CandidatePublication] = []

            for rank, paper in enumerate(raw_items):
                title = (paper.get("title") or "").strip()
                if not title:
                    continue
                authors = [
                    a.get("name", "").strip()
                    for a in (paper.get("authors") or [])
                    if a.get("name")
                ]
                ext_ids = paper.get("externalIds") or {}
                doi = normalize_doi(ext_ids.get("DOI"))
                oa_pdf = (paper.get("openAccessPdf") or {}).get("url")
                url = paper.get("url") or (f"https://doi.org/{doi}" if doi else "https://www.semanticscholar.org")
                items.append(
                    CandidatePublication(
                        original_title=title,
                        authors=authors,
                        publication_year=paper.get("year"),
                        publisher=paper.get("venue") or "Semantic Scholar",
                        language=language or "en",
                        doi=doi,
                        doi_or_url=f"https://doi.org/{doi}" if doi else url,
                        license_info=None,
                        is_oa=bool(paper.get("isOpenAccess") or oa_pdf),
                        pdf_url=oa_pdf,
                        abstract_original=paper.get("abstract"),
                        source_provider=self.provider_name,
                        document_type="paper",
                        citations_count=int(paper.get("citationCount") or 0),
                        relevance_score=max(0.2, 0.92 - rank * 0.08),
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
