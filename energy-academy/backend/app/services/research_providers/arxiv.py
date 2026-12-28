"""arXiv API Atom XML connector with direct open-access PDF link extraction."""

from __future__ import annotations

import time
import xml.etree.ElementTree as ET
from typing import Any

import httpx

from app.services.research_providers.base import (
    BaseProvider,
    CandidatePublication,
    ProviderSearchResult,
    global_rate_limit_tracker,
)

ARXIV_API_URL = "https://export.arxiv.org/api/query"
ATOM_NS = "{http://www.w3.org/2005/Atom}"
OPENSEARCH_NS = "{http://a9.com/-/spec/opensearch/1.1/}"


class ArxivProvider(BaseProvider):
    """Real arXiv API connector parsing Atom XML feeds and extracting OA PDF links."""

    provider_name = "arxiv"

    def __init__(self, *, client: httpx.AsyncClient | None = None) -> None:
        super().__init__(client=client, rate_per_second=2.0, timeout=12.0)

    def _headers(self) -> dict[str, str]:
        return {**super()._headers(), "Accept": "application/atom+xml"}

    async def search(
        self,
        query: str,
        *,
        language: str | None = None,
        limit: int = 5,
    ) -> ProviderSearchResult:
        start = time.monotonic()
        params: dict[str, Any] = {
            "search_query": f"all:{query}",
            "start": 0,
            "max_results": max(1, min(limit, 20)),
        }
        try:
            resp = await self._request_with_retry(ARXIV_API_URL, params=params)
            latency_ms = int((time.monotonic() - start) * 1000)

            if resp.status_code == 429:
                global_rate_limit_tracker.record(
                    self.provider_name, status="rate_limited", latency_ms=latency_ms
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="rate_limited",
                    latency_ms=latency_ms,
                    error_message="arXiv rate limited (HTTP 429)",
                )

            if resp.status_code != 200:
                global_rate_limit_tracker.record(
                    self.provider_name, status="error", latency_ms=latency_ms, error=f"HTTP {resp.status_code}"
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="error",
                    latency_ms=latency_ms,
                    error_message=f"arXiv HTTP {resp.status_code}",
                )

            root = ET.fromstring(resp.text)
            total_el = root.find(f"{OPENSEARCH_NS}totalResults")
            total = int(total_el.text) if total_el is not None and total_el.text else 0
            entries = root.findall(f"{ATOM_NS}entry")
            items: list[CandidatePublication] = []

            for rank, entry in enumerate(entries):
                title_el = entry.find(f"{ATOM_NS}title")
                title = " ".join((title_el.text or "").split()) if title_el is not None else ""
                if not title:
                    continue

                authors = [
                    " ".join((a.find(f"{ATOM_NS}name").text or "").split())  # type: ignore[union-attr]
                    for a in entry.findall(f"{ATOM_NS}author")
                    if a.find(f"{ATOM_NS}name") is not None and a.find(f"{ATOM_NS}name").text  # type: ignore[union-attr]
                ]

                published_el = entry.find(f"{ATOM_NS}published")
                year = None
                if published_el is not None and published_el.text and len(published_el.text) >= 4:
                    try:
                        year = int(published_el.text[:4])
                    except ValueError:
                        year = None

                id_el = entry.find(f"{ATOM_NS}id")
                entry_url = (id_el.text or "").strip() if id_el is not None else "https://arxiv.org"

                pdf_url = None
                for link in entry.findall(f"{ATOM_NS}link"):
                    if link.attrib.get("title") == "pdf" or link.attrib.get("type") == "application/pdf":
                        pdf_url = link.attrib.get("href")
                        break
                if not pdf_url and "/abs/" in entry_url:
                    pdf_url = entry_url.replace("/abs/", "/pdf/") + ".pdf"

                summary_el = entry.find(f"{ATOM_NS}summary")
                abstract = " ".join((summary_el.text or "").split()) if summary_el is not None else None

                items.append(
                    CandidatePublication(
                        original_title=title,
                        authors=authors,
                        publication_year=year,
                        publisher="arXiv",
                        language=language or "en",
                        doi=None,
                        doi_or_url=entry_url,
                        license_info="cc-by",
                        is_oa=True,
                        pdf_url=pdf_url,
                        abstract_original=abstract,
                        source_provider=self.provider_name,
                        document_type="paper",
                        citations_count=0,
                        relevance_score=max(0.2, 0.88 - rank * 0.08),
                    )
                )

            global_rate_limit_tracker.record(self.provider_name, status="ok", latency_ms=latency_ms)
            return ProviderSearchResult(
                provider=self.provider_name,
                status="ok",
                items=items,
                total_available=total or len(items),
                latency_ms=latency_ms,
            )
        except Exception as exc:
            latency_ms = int((time.monotonic() - start) * 1000)
            err_msg = str(exc) or type(exc).__name__
            global_rate_limit_tracker.record(
                self.provider_name, status="error", latency_ms=latency_ms, error=err_msg
            )
            return ProviderSearchResult(
                provider=self.provider_name,
                status="error",
                latency_ms=latency_ms,
                error_message=err_msg,
            )
