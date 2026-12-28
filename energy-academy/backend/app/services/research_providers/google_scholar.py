"""Authorized Google Scholar connector via SerpAPI (strictly config-gated, never simulated)."""

from __future__ import annotations

import re
import time
from typing import Any

import httpx

from app.core.config import settings
from app.services.research_providers.base import (
    BaseProvider,
    CandidatePublication,
    ProviderSearchResult,
    global_rate_limit_tracker,
)

SERPAPI_SEARCH_URL = "https://serpapi.com/search.json"


class GoogleScholarProvider(BaseProvider):
    """Authorized Google Scholar search provider via SerpAPI.

    When SERPAPI_API_KEY is unset, cleanly returns status='unconfigured' with empty items.
    NEVER fabricates or simulates search results.
    """

    provider_name = "google_scholar"

    def __init__(self, *, client: httpx.AsyncClient | None = None, api_key: str | None = None) -> None:
        super().__init__(client=client, rate_per_second=2.0, timeout=12.0)
        self._explicit_api_key = api_key

    async def search(
        self,
        query: str,
        *,
        language: str | None = None,
        limit: int = 5,
    ) -> ProviderSearchResult:
        api_key = (self._explicit_api_key if self._explicit_api_key is not None else settings.SERPAPI_API_KEY).strip()
        if not api_key:
            global_rate_limit_tracker.record(
                self.provider_name, status="unconfigured", latency_ms=0
            )
            return ProviderSearchResult(
                provider=self.provider_name,
                status="unconfigured",
                items=[],
                total_available=0,
                latency_ms=0,
                error_message="SERPAPI_API_KEY not configured",
            )

        start = time.monotonic()
        params: dict[str, Any] = {
            "engine": "google_scholar",
            "q": query,
            "num": max(1, min(limit, 20)),
            "api_key": api_key,
        }
        if language in ("ru", "en", "uz"):
            params["hl"] = language

        try:
            resp = await self._request_with_retry(SERPAPI_SEARCH_URL, params=params)
            latency_ms = int((time.monotonic() - start) * 1000)

            if resp.status_code == 429:
                global_rate_limit_tracker.record(
                    self.provider_name, status="rate_limited", latency_ms=latency_ms
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="rate_limited",
                    latency_ms=latency_ms,
                    error_message="SerpAPI Google Scholar rate limited (HTTP 429)",
                )

            if resp.status_code != 200:
                global_rate_limit_tracker.record(
                    self.provider_name, status="error", latency_ms=latency_ms, error=f"HTTP {resp.status_code}"
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="error",
                    latency_ms=latency_ms,
                    error_message=f"SerpAPI HTTP {resp.status_code}",
                )

            data = resp.json()
            organic = data.get("organic_results") or []
            items: list[CandidatePublication] = []

            for rank, res in enumerate(organic):
                title = (res.get("title") or "").strip()
                if not title:
                    continue
                pub_info = res.get("publication_info") or {}
                summary_line = pub_info.get("summary") or ""
                authors = [
                    a.get("name", "").strip()
                    for a in (pub_info.get("authors") or [])
                    if a.get("name")
                ]
                year_match = re.search(r"\b(19\d{2}|20\d{2})\b", summary_line)
                year = int(year_match.group(1)) if year_match else None

                pdf_url = None
                for resource in res.get("resources") or []:
                    if (resource.get("file_format") or "").upper() == "PDF":
                        pdf_url = resource.get("link")
                        break

                citations = int(((res.get("inline_links") or {}).get("cited_by") or {}).get("total") or 0)
                items.append(
                    CandidatePublication(
                        original_title=title,
                        authors=authors,
                        publication_year=year,
                        publisher=summary_line or "Google Scholar",
                        language=language or "en",
                        doi=None,
                        doi_or_url=res.get("link") or "https://scholar.google.com",
                        license_info=None,
                        is_oa=bool(pdf_url),
                        pdf_url=pdf_url,
                        abstract_original=res.get("snippet"),
                        source_provider=self.provider_name,
                        document_type="paper",
                        citations_count=citations,
                        relevance_score=max(0.2, 0.94 - rank * 0.08),
                    )
                )

            global_rate_limit_tracker.record(self.provider_name, status="ok", latency_ms=latency_ms)
            return ProviderSearchResult(
                provider=self.provider_name,
                status="ok",
                items=items,
                total_available=len(items),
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
