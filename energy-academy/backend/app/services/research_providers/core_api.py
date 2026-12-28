"""CORE v3 API connector for open-access institutional and university repository papers."""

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

CORE_SEARCH_URL = "https://api.core.ac.uk/v3/search/works"


class CoreAPIProvider(BaseProvider):
    """Real CORE v3 API connector with optional Bearer token via CORE_API_KEY."""

    provider_name = "core"

    def __init__(self, *, client: httpx.AsyncClient | None = None) -> None:
        super().__init__(client=client, rate_per_second=3.0, timeout=14.0)

    async def search(
        self,
        query: str,
        *,
        language: str | None = None,
        limit: int = 5,
    ) -> ProviderSearchResult:
        start = time.monotonic()
        params: dict[str, Any] = {
            "q": query,
            "limit": max(1, min(limit, 20)),
        }
        headers: dict[str, str] = {}
        api_key = settings.CORE_API_KEY.strip()
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"

        try:
            resp = await self._request_with_retry(CORE_SEARCH_URL, params=params, headers=headers)
            latency_ms = int((time.monotonic() - start) * 1000)

            if resp.status_code == 429:
                global_rate_limit_tracker.record(
                    self.provider_name, status="rate_limited", latency_ms=latency_ms
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="rate_limited",
                    latency_ms=latency_ms,
                    error_message="CORE API rate limited (HTTP 429)",
                )

            if resp.status_code != 200:
                global_rate_limit_tracker.record(
                    self.provider_name, status="error", latency_ms=latency_ms, error=f"HTTP {resp.status_code}"
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="error",
                    latency_ms=latency_ms,
                    error_message=f"CORE API HTTP {resp.status_code}",
                )

            payload = resp.json()
            raw_items = payload.get("results") or []
            total = int(payload.get("totalHits") or len(raw_items))
            items: list[CandidatePublication] = []

            for rank, work in enumerate(raw_items):
                title = (work.get("title") or "").strip()
                if not title:
                    continue

                authors = []
                for a in work.get("authors") or []:
                    if isinstance(a, dict) and a.get("name"):
                        authors.append(a["name"].strip())
                    elif isinstance(a, str) and a.strip():
                        authors.append(a.strip())

                doi = normalize_doi(work.get("doi"))
                pdf_url = work.get("downloadUrl") or None
                source_urls = work.get("sourceFulltextUrls") or []
                if not pdf_url and source_urls:
                    pdf_url = source_urls[0]

                doi_or_url = (
                    f"https://doi.org/{doi}"
                    if doi
                    else (pdf_url or f"https://core.ac.uk/works/{work.get('id', '')}")
                )
                lang_obj = work.get("language")
                if isinstance(lang_obj, dict):
                    work_lang = (lang_obj.get("code") or language or "en").lower()
                else:
                    work_lang = (str(lang_obj) if lang_obj else language or "en").lower()

                items.append(
                    CandidatePublication(
                        original_title=title,
                        authors=authors,
                        publication_year=work.get("yearPublished"),
                        publisher=work.get("publisher") or "CORE Repository",
                        language=work_lang[:2],
                        doi=doi,
                        doi_or_url=doi_or_url,
                        license_info=work.get("license"),
                        is_oa=True,
                        pdf_url=pdf_url,
                        abstract_original=work.get("abstract"),
                        source_provider=self.provider_name,
                        document_type="paper",
                        citations_count=int(work.get("citationCount") or 0),
                        relevance_score=max(0.2, 0.90 - rank * 0.08),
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
