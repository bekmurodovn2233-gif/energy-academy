"""Open-access journal & institutional repository connectors: DOAJ, OpenAIRE, and OAI-PMH harvester."""

from __future__ import annotations

import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
from typing import Any

import httpx

from app.services.research_providers.base import (
    BaseProvider,
    CandidatePublication,
    ProviderSearchResult,
    global_rate_limit_tracker,
    normalize_doi,
)

DOAJ_SEARCH_URL = "https://doaj.org/api/search/articles"
OPENAIRE_SEARCH_URL = "https://api.openaire.eu/search/publications"


class DOAJProvider(BaseProvider):
    """Real Directory of Open Access Journals (DOAJ) API connector."""

    provider_name = "doaj"

    def __init__(self, *, client: httpx.AsyncClient | None = None) -> None:
        super().__init__(client=client, rate_per_second=4.0, timeout=12.0)

    async def search(
        self,
        query: str,
        *,
        language: str | None = None,
        limit: int = 5,
    ) -> ProviderSearchResult:
        start = time.monotonic()
        encoded_q = urllib.parse.quote(query, safe="")
        url = f"{DOAJ_SEARCH_URL}/{encoded_q}"
        params = {"pageSize": max(1, min(limit, 20))}
        try:
            resp = await self._request_with_retry(url, params=params)
            latency_ms = int((time.monotonic() - start) * 1000)

            if resp.status_code != 200:
                status = "rate_limited" if resp.status_code == 429 else "error"
                global_rate_limit_tracker.record(
                    self.provider_name, status=status, latency_ms=latency_ms, error=f"HTTP {resp.status_code}"
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status=status,
                    latency_ms=latency_ms,
                    error_message=f"DOAJ HTTP {resp.status_code}",
                )

            data = resp.json()
            raw_items = data.get("results") or []
            total = int(data.get("total") or len(raw_items))
            items: list[CandidatePublication] = []

            for rank, rec in enumerate(raw_items):
                bib = rec.get("bibjson") or {}
                title = (bib.get("title") or "").strip()
                if not title:
                    continue

                authors = [
                    a.get("name", "").strip()
                    for a in (bib.get("author") or [])
                    if a.get("name")
                ]
                year = None
                if bib.get("year"):
                    try:
                        year = int(bib["year"])
                    except (TypeError, ValueError):
                        year = None

                doi = None
                for ident in bib.get("identifier") or []:
                    if (ident.get("type") or "").lower() == "doi":
                        doi = normalize_doi(ident.get("id"))
                        break

                link_url = None
                pdf_url = None
                for link in bib.get("link") or []:
                    href = link.get("url")
                    if not href:
                        continue
                    if (link.get("content_type") or "").lower() == "pdf" or href.lower().endswith(".pdf"):
                        pdf_url = href
                    if not link_url:
                        link_url = href

                journal = bib.get("journal") or {}
                publisher = journal.get("publisher") or journal.get("title") or "DOAJ"
                langs = journal.get("language") or []
                work_lang = (langs[0][:2].lower() if langs else (language or "en"))

                lic_list = bib.get("license") or []
                license_info = None
                if lic_list and isinstance(lic_list[0], dict):
                    license_info = (lic_list[0].get("type") or "cc-by").lower()

                items.append(
                    CandidatePublication(
                        original_title=title,
                        authors=authors,
                        publication_year=year,
                        publisher=publisher,
                        language=work_lang,
                        doi=doi,
                        doi_or_url=f"https://doi.org/{doi}" if doi else (link_url or "https://doaj.org"),
                        license_info=license_info or "cc-by",
                        is_oa=True,
                        pdf_url=pdf_url,
                        abstract_original=bib.get("abstract"),
                        source_provider=self.provider_name,
                        document_type="paper",
                        relevance_score=max(0.2, 0.86 - rank * 0.08),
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


class OpenAIREProvider(BaseProvider):
    """Real OpenAIRE Research Graph API connector for European & institutional OA repositories."""

    provider_name = "openaire"

    def __init__(self, *, client: httpx.AsyncClient | None = None) -> None:
        super().__init__(client=client, rate_per_second=3.0, timeout=14.0)

    @staticmethod
    def _extract_val(field: Any) -> str | None:
        if isinstance(field, dict):
            return field.get("$")
        if isinstance(field, list) and field:
            first = field[0]
            return first.get("$") if isinstance(first, dict) else str(first)
        if isinstance(field, str):
            return field
        return None

    async def search(
        self,
        query: str,
        *,
        language: str | None = None,
        limit: int = 5,
    ) -> ProviderSearchResult:
        start = time.monotonic()
        params: dict[str, Any] = {
            "keywords": query,
            "size": max(1, min(limit, 20)),
            "format": "json",
        }
        try:
            resp = await self._request_with_retry(OPENAIRE_SEARCH_URL, params=params)
            latency_ms = int((time.monotonic() - start) * 1000)

            if resp.status_code != 200:
                status = "rate_limited" if resp.status_code == 429 else "error"
                global_rate_limit_tracker.record(
                    self.provider_name, status=status, latency_ms=latency_ms, error=f"HTTP {resp.status_code}"
                )
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status=status,
                    latency_ms=latency_ms,
                    error_message=f"OpenAIRE HTTP {resp.status_code}",
                )

            data = resp.json()
            results_container = ((data.get("response") or {}).get("results") or {}).get("result") or []
            if isinstance(results_container, dict):
                results_container = [results_container]

            items: list[CandidatePublication] = []
            for rank, res in enumerate(results_container):
                oaf = (((res.get("metadata") or {}).get("oaf:entity") or {}).get("oaf:result") or {})
                title = (self._extract_val(oaf.get("title")) or "").strip()
                if not title:
                    continue

                creators = oaf.get("creator") or []
                if isinstance(creators, dict):
                    creators = [creators]
                authors = [
                    val.strip()
                    for c in creators
                    if (val := self._extract_val(c))
                ]

                date_str = self._extract_val(oaf.get("dateofacceptance")) or ""
                year_match = re.search(r"\b(19\d{2}|20\d{2})\b", date_str)
                year = int(year_match.group(1)) if year_match else None

                publisher = self._extract_val(oaf.get("publisher")) or "OpenAIRE Repository"
                abstract = self._extract_val(oaf.get("description"))

                pid_list = oaf.get("pid") or []
                if isinstance(pid_list, dict):
                    pid_list = [pid_list]
                doi = None
                for p in pid_list:
                    if isinstance(p, dict) and (p.get("@classid") or "").lower() == "doi":
                        doi = normalize_doi(p.get("$"))
                        break

                best_access = oaf.get("bestaccessright") or {}
                is_oa = (best_access.get("@classid") or "").upper() == "OPEN"
                url = f"https://doi.org/{doi}" if doi else "https://explore.openaire.eu"

                items.append(
                    CandidatePublication(
                        original_title=title,
                        authors=authors,
                        publication_year=year,
                        publisher=publisher,
                        language=language or "en",
                        doi=doi,
                        doi_or_url=url,
                        license_info="cc-by" if is_oa else None,
                        is_oa=is_oa,
                        pdf_url=None,
                        abstract_original=abstract,
                        source_provider=self.provider_name,
                        document_type="paper",
                        relevance_score=max(0.2, 0.85 - rank * 0.08),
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


class OAIPMHHarvester(BaseProvider):
    """Generic OAI-PMH institutional repository harvester (ListRecords Dublin Core XML parser)."""

    provider_name = "oai_pmh"

    def __init__(
        self,
        base_url: str,
        *,
        client: httpx.AsyncClient | None = None,
        metadata_prefix: str = "oai_dc",
    ) -> None:
        super().__init__(client=client, rate_per_second=2.0, timeout=14.0)
        self.base_url = base_url
        self.metadata_prefix = metadata_prefix

    def _headers(self) -> dict[str, str]:
        return {**super()._headers(), "Accept": "application/xml"}

    async def search(
        self,
        query: str,
        *,
        language: str | None = None,
        limit: int = 10,
    ) -> ProviderSearchResult:
        """Harvest OAI-PMH ListRecords and filter Dublin Core records matching query keywords."""
        start = time.monotonic()
        params = {"verb": "ListRecords", "metadataPrefix": self.metadata_prefix}
        try:
            resp = await self._request_with_retry(self.base_url, params=params)
            latency_ms = int((time.monotonic() - start) * 1000)
            if resp.status_code != 200:
                return ProviderSearchResult(
                    provider=self.provider_name,
                    status="error",
                    latency_ms=latency_ms,
                    error_message=f"OAI-PMH HTTP {resp.status_code}",
                )

            root = ET.fromstring(resp.text)
            dc_ns = "{http://purl.org/dc/elements/1.1/}"
            keywords = [w for w in re.findall(r"[a-zа-яё0-9]{3,}", query.lower())]
            items: list[CandidatePublication] = []

            for record in root.iter():
                if not record.tag.endswith("record"):
                    continue
                titles = [el.text.strip() for el in record.iter(f"{dc_ns}title") if el.text]
                if not titles:
                    continue
                title = titles[0]
                descs = [el.text.strip() for el in record.iter(f"{dc_ns}description") if el.text]
                abstract = descs[0] if descs else None
                haystack = f"{title} {abstract or ''}".lower()
                if keywords and not any(k in haystack for k in keywords):
                    continue

                authors = [el.text.strip() for el in record.iter(f"{dc_ns}creator") if el.text]
                pubs = [el.text.strip() for el in record.iter(f"{dc_ns}publisher") if el.text]
                dates = [el.text.strip() for el in record.iter(f"{dc_ns}date") if el.text]
                year = None
                if dates:
                    m = re.search(r"\b(19\d{2}|20\d{2})\b", dates[0])
                    if m:
                        year = int(m.group(1))
                idents = [el.text.strip() for el in record.iter(f"{dc_ns}identifier") if el.text]
                url = next((i for i in idents if i.startswith("http")), self.base_url)
                doi = next((normalize_doi(i) for i in idents if normalize_doi(i)), None)
                langs = [el.text.strip().lower()[:2] for el in record.iter(f"{dc_ns}language") if el.text]
                rights = [el.text.strip() for el in record.iter(f"{dc_ns}rights") if el.text]

                items.append(
                    CandidatePublication(
                        original_title=title,
                        authors=authors,
                        publication_year=year,
                        publisher=pubs[0] if pubs else "Institutional Repository",
                        language=langs[0] if langs else (language or "ru"),
                        doi=doi,
                        doi_or_url=f"https://doi.org/{doi}" if doi else url,
                        license_info=rights[0] if rights else None,
                        is_oa=True,
                        pdf_url=url if url.lower().endswith(".pdf") else None,
                        abstract_original=abstract,
                        source_provider=self.provider_name,
                        document_type="paper",
                        relevance_score=0.80,
                    )
                )
                if len(items) >= limit:
                    break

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
            return ProviderSearchResult(
                provider=self.provider_name,
                status="error",
                latency_ms=latency_ms,
                error_message=str(exc),
            )
