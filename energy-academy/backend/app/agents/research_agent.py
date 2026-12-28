"""AGENT 1 — Research Agent: Multi-provider scientific literature discovery, RU-first ranking, deduplication."""

from __future__ import annotations

import asyncio
import math
from dataclasses import dataclass, field

import httpx

from app.services.glossary_ru_uz import expand_query_multilingual
from app.services.research_providers import (
    ArxivProvider,
    BaseProvider,
    CandidatePublication,
    CoreAPIProvider,
    CrossrefProvider,
    DOAJProvider,
    GoogleScholarProvider,
    OpenAIREProvider,
    OpenAlexProvider,
    ProviderSearchResult,
    SemanticScholarProvider,
)

# All 10 required engineering search categories
CATEGORY_CONFIG: dict[str, dict[str, object]] = {
    "thermal_power": {
        "name_en": "Thermal Power Engineering",
        "name_uz": "Issiqlik energetikasi",
        "ru_keywords": ["теплоэнергетика", "ТЭС", "парогазовая установка"],
        "en_keywords": ["thermal power plant", "combined cycle"],
    },
    "thermodynamics": {
        "name_en": "Thermodynamics",
        "name_uz": "Termodinamika",
        "ru_keywords": ["техническая термодинамика", "цикл Ренкина", "энтальпия"],
        "en_keywords": ["engineering thermodynamics", "Rankine cycle"],
    },
    "boilers_turbines": {
        "name_en": "Steam Boilers and Turbines",
        "name_uz": "Bug' qozonlari va turbinalar",
        "ru_keywords": ["паровой котел", "КПД котла", "паровая турбина"],
        "en_keywords": ["steam boiler efficiency", "steam turbine"],
    },
    "solar_pv": {
        "name_en": "Solar Photovoltaic Engineering",
        "name_uz": "Quyosh fotoelektr muhandisligi",
        "ru_keywords": ["солнечная электростанция", "фотоэлектрический модуль", "MPPT"],
        "en_keywords": ["solar photovoltaic", "PV array design"],
    },
    "bess": {
        "name_en": "Battery Energy Storage Systems",
        "name_uz": "Energiya saqlash tizimlari",
        "ru_keywords": ["системы накопления энергии", "литий-ионный аккумулятор"],
        "en_keywords": ["battery energy storage system", "BESS grid"],
    },
    "electrical_power": {
        "name_en": "Electrical Power Engineering",
        "name_uz": "Elektr energetikasi",
        "ru_keywords": ["электроэнергетика", "подстанция", "силовой трансформатор"],
        "en_keywords": ["electrical power systems", "substation transformer"],
    },
    "energy_auditing": {
        "name_en": "Energy Auditing",
        "name_uz": "Energetik audit",
        "ru_keywords": ["энергоаудит", "энергетическое обследование", "ISO 50002"],
        "en_keywords": ["energy audit", "building thermal loss"],
    },
    "energy_efficiency": {
        "name_en": "Energy Efficiency",
        "name_uz": "Energiya samaradorligi",
        "ru_keywords": ["энергоэффективность", "энергосбережение", "удельный расход"],
        "en_keywords": ["energy efficiency", "specific energy consumption"],
    },
    "heat_transfer": {
        "name_en": "Heat Transfer",
        "name_uz": "Issiqlik almashinuvi",
        "ru_keywords": ["теплообмен", "теплопередача", "теплообменник"],
        "en_keywords": ["heat transfer", "heat exchanger"],
    },
    "industrial_energy": {
        "name_en": "Industrial Energy Systems",
        "name_uz": "Sanoat energetika tizimlari",
        "ru_keywords": ["промышленная теплоэнергетика", "утилизация тепла", "когенерация"],
        "en_keywords": ["industrial energy systems", "waste heat recovery"],
    },
}


@dataclass
class DiscoveryBatch:
    """Output of Agent 1 containing deduplicated, RU-prioritized publications and provider statuses."""

    original_query: str
    ru_query: str
    en_query: str
    category: str | None
    candidates: list[CandidatePublication] = field(default_factory=list)
    provider_statuses: list[dict[str, object]] = field(default_factory=list)
    total_raw_found: int = 0
    duplicates_removed: int = 0


def compute_priority_score(pub: CandidatePublication) -> float:
    """RU-first priority ranking formula from architecture spec."""
    lang_bonus = 0.25 if pub.language == "ru" else (0.10 if pub.language == "en" else 0.0)
    oa_bonus = 0.15 if pub.is_oa else 0.0
    citation_bonus = min(0.10, math.log1p(max(pub.citations_count, 0)) / 50.0)
    return round(pub.relevance_score + lang_bonus + oa_bonus + citation_bonus, 4)


class ResearchAgent:
    """AGENT 1: Searches real scientific databases concurrently with RU-first prioritization."""

    agent_name = "research_agent"

    def __init__(
        self,
        *,
        providers: list[BaseProvider] | None = None,
        client: httpx.AsyncClient | None = None,
    ) -> None:
        if providers is not None:
            self.providers = providers
        else:
            self.providers = [
                OpenAlexProvider(client=client),
                CrossrefProvider(client=client),
                SemanticScholarProvider(client=client),
                CoreAPIProvider(client=client),
                ArxivProvider(client=client),
                GoogleScholarProvider(client=client),
                DOAJProvider(client=client),
                OpenAIREProvider(client=client),
            ]

    def build_queries(self, query: str, category: str | None = None) -> tuple[str, str]:
        """Expand user query (UZ/RU/EN) and optionally enrich with category keywords."""
        expanded = expand_query_multilingual(query)
        ru_q = expanded.ru_query
        en_q = expanded.en_query

        if category and category in CATEGORY_CONFIG:
            cfg = CATEGORY_CONFIG[category]
            ru_kws = cfg["ru_keywords"]
            en_kws = cfg["en_keywords"]
            if isinstance(ru_kws, list) and ru_kws and ru_kws[0].lower() not in ru_q.lower():
                ru_q = f"{ru_q} {ru_kws[0]}".strip()
            if isinstance(en_kws, list) and en_kws and en_kws[0].lower() not in en_q.lower():
                en_q = f"{en_q} {en_kws[0]}".strip()

        return ru_q, en_q

    async def discover(
        self,
        query: str,
        *,
        category: str | None = None,
        languages: list[str] | None = None,
        providers_filter: list[str] | None = None,
        limit_per_provider: int = 5,
        provider_timeout: float = 8.0,
    ) -> DiscoveryBatch:
        """Run concurrent searches across all providers for RU and EN variants, deduplicate & rank."""
        langs = languages or ["ru", "en"]
        ru_q, en_q = self.build_queries(query, category=category)
        allowed_providers = {p.lower() for p in providers_filter} if providers_filter else None

        coros = []
        meta_keys: list[tuple[str, str]] = []

        async def _guarded_search(prov: BaseProvider, q: str, lang: str) -> ProviderSearchResult:
            try:
                return await asyncio.wait_for(
                    prov.search(q, language=lang, limit=limit_per_provider),
                    timeout=provider_timeout,
                )
            except asyncio.TimeoutError:
                return ProviderSearchResult(
                    provider=prov.provider_name,
                    status="error",
                    items=[],
                    error_message=f"Provider timed out after {provider_timeout:.1f}s",
                )

        for provider in self.providers:
            if allowed_providers is not None and provider.provider_name.lower() not in allowed_providers:
                continue
            if "ru" in langs and provider.provider_name in (
                "openalex",
                "crossref",
                "core",
                "google_scholar",
                "doaj",
                "openaire",
                "oai_pmh",
            ):
                coros.append(_guarded_search(provider, ru_q, "ru"))
                meta_keys.append((provider.provider_name, "ru"))
            if "en" in langs:
                coros.append(_guarded_search(provider, en_q, "en"))
                meta_keys.append((provider.provider_name, "en"))

        raw_results = await asyncio.gather(*coros, return_exceptions=True)

        provider_statuses: list[dict[str, object]] = []
        all_candidates: list[CandidatePublication] = []

        for (prov_name, lang), res in zip(meta_keys, raw_results, strict=False):
            if isinstance(res, Exception):
                provider_statuses.append(
                    {
                        "provider": prov_name,
                        "language": lang,
                        "status": "error",
                        "count": 0,
                        "latency_ms": 0,
                        "error_message": str(res),
                    }
                )
                continue
            assert isinstance(res, ProviderSearchResult)
            provider_statuses.append(
                {
                    "provider": res.provider,
                    "language": lang,
                    "status": res.status,
                    "count": len(res.items),
                    "total_available": res.total_available,
                    "latency_ms": res.latency_ms,
                    "error_message": res.error_message,
                }
            )
            all_candidates.extend(res.items)

        # Deduplicate by DOI / title+year hash, keeping higher-scoring or OA-richer version
        deduped: dict[str, CandidatePublication] = {}
        duplicates = 0
        for cand in all_candidates:
            h = cand.compute_dedup_hash()
            if h not in deduped:
                deduped[h] = cand
            else:
                duplicates += 1
                existing = deduped[h]
                # Prefer the record that has PDF URL, license, or higher priority score
                if (cand.pdf_url and not existing.pdf_url) or (
                    compute_priority_score(cand) > compute_priority_score(existing)
                ):
                    deduped[h] = cand

        ranked = sorted(deduped.values(), key=compute_priority_score, reverse=True)

        return DiscoveryBatch(
            original_query=query,
            ru_query=ru_q,
            en_query=en_q,
            category=category,
            candidates=ranked,
            provider_statuses=provider_statuses,
            total_raw_found=len(all_candidates),
            duplicates_removed=duplicates,
        )
