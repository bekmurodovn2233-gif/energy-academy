"""OpenAlex API scientific literature connector (RU + EN support, inverted-index abstract decoder)."""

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

OPENALEX_WORKS_URL = "https://api.openalex.org/works"


def decode_inverted_abstract(inverted_index: dict[str, list[int]] | None) -> str | None:
    """Reconstruct plain-text abstract from OpenAlex abstract_inverted_index."""
    if not inverted_index or not isinstance(inverted_index, dict):
        return None
    positions: list[tuple[int, str]] = []
    for word, idxs in inverted_index.items():
        for idx in idxs:
            positions.append((idx, word))
    if not positions:
        return None
    positions.sort(key=lambda pair: pair[0])
    return " ".join(word for _, word in positions)


def _map_document_type(openalex_type: str | None) -> str:
    t = (openalex_type or "").lower()
    if "book" in t or "monograph" in t:
        return "book"
    if "dissertation" in t or "thesis" in t:
        return "thesis"
    if "report" in t:
        return "report"
    return "paper"


class OpenAlexProvider(BaseProvider):
    """Real OpenAlex API provider supporting Russian (`filter=language:ru`) and English discovery."""

    provider_name = "openalex"

    def __init__(self, *, client: httpx.AsyncClient | None = None) -> None:
        super().__init__(client=client, rate_per_second=8.0, timeout=12.0)

    async def search(
        self,
        query: str,
        *,
        language: str | None = None,
        limit: int = 5,
    ) -> ProviderSearchResult:
        start = time.monotonic()
        params: dict[str, Any] = {
            "search": query,
            "per-page": max(1, min(limit, 25)),
        }
        if language in ("ru", "en", "uz"):
            params["filter"] = f"language:{language}"
        if settings.OPENALEX_EMAIL.strip():
            params["mailto"] = settings.OPENALEX_EMAIL.strip()

        try:
            resp = await self._request_with_retry(OPENALEX_WORKS_URL, params=params)
            latency_ms = int((time.monotonic() - start) * 1000)

            if resp.status_code == 429:
                global_rate_limit_tracker.record(
                    self.provider_name, status="rate_limited", latency_ms=latency_ms
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="rate_limited",
                    latency_ms=latency_ms,
                    error_message="OpenAlex rate limited (HTTP 429)",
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
                    error_message=f"OpenAlex HTTP {resp.status_code}",
                )

            data = resp.json()
            results = data.get("results", []) or []
            total = int((data.get("meta") or {}).get("count") or len(results))
            items: list[CandidatePublication] = []

            for rank, work in enumerate(results):
                title = (work.get("title") or work.get("display_name") or "").strip()
                if not title:
                    continue

                authors = [
                    a.get("author", {}).get("display_name", "").strip()
                    for a in (work.get("authorships") or [])
                    if a.get("author", {}).get("display_name")
                ]

                primary_loc = work.get("primary_location") or {}
                best_oa = work.get("best_oa_location") or {}
                source_info = primary_loc.get("source") or {}
                oa_info = work.get("open_access") or {}

                doi = normalize_doi(work.get("doi"))
                landing_url = (
                    primary_loc.get("landing_page_url")
                    or best_oa.get("landing_page_url")
                    or work.get("id")
                    or ""
                )
                doi_or_url = f"https://doi.org/{doi}" if doi else landing_url
                pdf_url = best_oa.get("pdf_url") or primary_loc.get("pdf_url") or oa_info.get("oa_url")
                license_info = best_oa.get("license") or primary_loc.get("license")
                is_oa = bool(oa_info.get("is_oa") or best_oa.get("is_oa"))
                publisher = source_info.get("host_organization_name") or source_info.get("display_name")
                abstract = decode_inverted_abstract(work.get("abstract_inverted_index"))
                work_lang = (work.get("language") or language or "en").lower()

                items.append(
                    CandidatePublication(
                        original_title=title,
                        authors=authors,
                        publication_year=work.get("publication_year"),
                        publisher=publisher,
                        language=work_lang,
                        doi=doi,
                        doi_or_url=doi_or_url or "https://openalex.org",
                        license_info=license_info,
                        is_oa=is_oa,
                        pdf_url=pdf_url,
                        abstract_original=abstract,
                        source_provider=self.provider_name,
                        document_type=_map_document_type(work.get("type")),
                        citations_count=int(work.get("cited_by_count") or 0),
                        relevance_score=max(0.2, 1.0 - rank * 0.08),
                        raw_metadata={"openalex_id": work.get("id")},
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
