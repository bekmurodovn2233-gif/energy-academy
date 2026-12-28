"""Dimension 1 Tests — Search Accuracy, RU-First Ranking, Query Expansion & All 7 Provider Families."""

from __future__ import annotations

import asyncio
from unittest.mock import patch

import httpx
import pytest

from app.agents.research_agent import CATEGORY_CONFIG, ResearchAgent, compute_priority_score
from app.services.glossary_ru_uz import (
    detect_query_language,
    expand_query_multilingual,
    extract_canonical_concepts,
)
from app.services.research_providers import (
    ArxivProvider,
    CandidatePublication,
    CoreAPIProvider,
    CrossrefProvider,
    DOAJProvider,
    GoogleScholarProvider,
    OAIPMHHarvester,
    OpenAIREProvider,
    OpenAlexProvider,
    SemanticScholarProvider,
    normalize_doi,
)


def test_all_10_categories_configured_and_produce_ru_en_queries() -> None:
    expected_categories = {
        "thermal_power",
        "thermodynamics",
        "boilers_turbines",
        "solar_pv",
        "bess",
        "electrical_power",
        "energy_auditing",
        "energy_efficiency",
        "heat_transfer",
        "industrial_energy",
    }
    assert set(CATEGORY_CONFIG.keys()) == expected_categories

    agent = ResearchAgent(providers=[])
    for cat in expected_categories:
        ru_q, en_q = agent.build_queries("efficiency analysis", category=cat)
        assert ru_q.strip()
        assert en_q.strip()
        assert len(ru_q) > 3
        assert len(en_q) > 3


def test_uzbek_query_expansion_and_language_detection_fix() -> None:
    # Hero Uzbek query expansion
    exp = expand_query_multilingual("Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari")
    assert exp.detected_lang == "uz"
    assert "повышение КПД парового котла" in exp.ru_query
    assert "steam boiler efficiency improvement" in exp.en_query

    # Bugfix #2 verification: English queries containing "sh"/"ch" MUST be detected as "en", NOT "uz"
    for en_q in (
        "heat exchanger thermal shock analysis",
        "flash steam boiler research",
        "photovoltaic efficiency research",
    ):
        assert detect_query_language(en_q) == "en", f"Misclassified English query: {en_q}"

    # Russian detection
    assert detect_query_language("Повышение КПД парового котла на ТЭС") == "ru"
    ru_exp = expand_query_multilingual("Повышение КПД парового котла")
    assert ru_exp.detected_lang == "ru"
    assert "boiler" in ru_exp.en_query.lower()

    # English expansion maps to Russian terms
    en_exp = expand_query_multilingual("steam boiler heat exchanger")
    assert en_exp.detected_lang == "en"
    assert "паровой котел" in en_exp.ru_query.lower() or "теплообменник" in en_exp.ru_query.lower()


def test_ru_first_priority_ranking_beats_en_at_equal_relevance() -> None:
    ru_pub = CandidatePublication(
        original_title="Повышение КПД парового котла",
        authors=["Иванов И.И."],
        publication_year=2023,
        publisher="Теплоэнергетика",
        language="ru",
        doi="10.1111/ru-boiler",
        doi_or_url="https://doi.org/10.1111/ru-boiler",
        license_info="cc-by",
        is_oa=True,
        pdf_url="https://example.org/ru.pdf",
        abstract_original="Анализ КПД.",
        source_provider="openalex",
        citations_count=10,
        relevance_score=0.75,
    )
    en_pub = CandidatePublication(
        original_title="Steam Boiler Efficiency Improvement",
        authors=["Smith J."],
        publication_year=2023,
        publisher="Energy",
        language="en",
        doi="10.1111/en-boiler",
        doi_or_url="https://doi.org/10.1111/en-boiler",
        license_info="cc-by",
        is_oa=True,
        pdf_url="https://example.org/en.pdf",
        abstract_original="Boiler analysis.",
        source_provider="openalex",
        citations_count=10,
        relevance_score=0.75,
    )
    assert compute_priority_score(ru_pub) > compute_priority_score(en_pub)
    assert normalize_doi("https://doi.org/10.1234/ABC") == "10.1234/abc"
    assert normalize_doi("not-a-doi") is None


@pytest.mark.asyncio
async def test_all_7_provider_families_mocked_and_dedup_and_429_backoff() -> None:
    s2_attempts = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal s2_attempts
        url = str(request.url)

        if "api.openalex.org/works" in url:
            return httpx.Response(
                200,
                json={
                    "meta": {"count": 1},
                    "results": [
                        {
                            "id": "https://openalex.org/W1",
                            "display_name": "Повышение КПД паровых котлов на ТЭС",
                            "publication_year": 2023,
                            "language": "ru",
                            "doi": "https://doi.org/10.1000/boiler.1",
                            "cited_by_count": 15,
                            "open_access": {"is_oa": True, "oa_url": "https://repo.ru/boiler1.pdf"},
                            "best_oa_location": {
                                "pdf_url": "https://repo.ru/boiler1.pdf",
                                "license": "cc-by",
                            },
                            "primary_location": {
                                "source": {"display_name": "Теплоэнергетика"},
                            },
                            "authorships": [{"author": {"display_name": "Петров А.В."}}],
                            "abstract_inverted_index": {
                                "Повышение": [0],
                                "КПД": [1],
                                "парового": [2],
                                "котла": [3],
                            },
                        }
                    ],
                },
            )

        if "api.crossref.org/works" in url:
            # Duplicate DOI of OpenAlex paper + unique EN paper
            return httpx.Response(
                200,
                json={
                    "message": {
                        "total-results": 2,
                        "items": [
                            {
                                "DOI": "10.1000/BOILER.1",
                                "title": ["Повышение КПД паровых котлов на ТЭС"],
                                "author": [{"given": "А.В.", "family": "Петров"}],
                                "issued": {"date-parts": [[2023]]},
                                "publisher": "Теплоэнергетика",
                                "language": "ru",
                                "license": [{"URL": "https://creativecommons.org/licenses/by/4.0/"}],
                                "abstract": "<jats:p>Снижение потерь тепла с уходящими газами.</jats:p>",
                            },
                            {
                                "DOI": "10.1000/boiler.en.2",
                                "title": ["Industrial Steam Boiler Thermal Efficiency"],
                                "author": [{"given": "John", "family": "Doe"}],
                                "issued": {"date-parts": [[2022]]},
                                "publisher": "Elsevier",
                                "language": "en",
                            },
                        ],
                    }
                },
            )

        if "api.semanticscholar.org" in url:
            s2_attempts += 1
            return httpx.Response(429, headers={"Retry-After": "1"}, json={"message": "Rate limit"})

        if "api.core.ac.uk" in url:
            return httpx.Response(
                200,
                json={
                    "totalHits": 1,
                    "results": [
                        {
                            "title": "Экономайзер и воздухоподогреватель парового котла",
                            "authors": [{"name": "Сидоров В.К."}],
                            "yearPublished": 2021,
                            "publisher": "МЭИ",
                            "language": {"code": "ru"},
                            "doi": "10.1000/core.3",
                            "downloadUrl": "https://core.ac.uk/download/pdf/123.pdf",
                            "abstract": "Утилизация тепла дымовых газов.",
                        }
                    ],
                },
            )

        if "export.arxiv.org/api/query" in url:
            atom_xml = """<?xml version="1.0" encoding="UTF-8"?>
            <feed xmlns="http://www.w3.org/2005/Atom">
              <entry>
                <id>http://arxiv.org/abs/2401.00001v1</id>
                <title>Heat Transfer Optimization in Steam Boilers</title>
                <summary>Thermodynamic optimization of boiler flue gas heat recovery.</summary>
                <published>2024-01-10T00:00:00Z</published>
                <author><name>Alice Engineer</name></author>
                <link title="pdf" href="http://arxiv.org/pdf/2401.00001v1" rel="related" type="application/pdf"/>
              </entry>
            </feed>"""
            return httpx.Response(200, text=atom_xml, headers={"content-type": "application/atom+xml"})

        if "doaj.org/api/search/articles" in url:
            return httpx.Response(
                200,
                json={
                    "total": 1,
                    "results": [
                        {
                            "bibjson": {
                                "title": "Оптимизация теплового баланса котла",
                                "author": [{"name": "Кузнецов Д.Н."}],
                                "year": "2023",
                                "journal": {"publisher": "DOAJ Energy", "language": ["RU"]},
                                "identifier": [{"type": "doi", "id": "10.1000/doaj.4"}],
                                "license": [{"type": "CC BY"}],
                                "link": [{"type": "fulltext", "url": "https://doaj.org/article/4.pdf"}],
                                "abstract": "Обратный тепловой баланс.",
                            }
                        }
                    ],
                },
            )

        if "api.openaire.eu/search/publications" in url:
            return httpx.Response(
                200,
                json={
                    "response": {
                        "results": {
                            "result": [
                                {
                                    "metadata": {
                                        "oaf:entity": {
                                            "oaf:result": {
                                                "title": {"$": "Waste Heat Recovery in Boilers"},
                                                "dateofacceptance": {"$": "2022-05-01"},
                                                "publisher": {"$": "OpenAIRE University"},
                                                "pid": [{"@classid": "doi", "$": "10.1000/openaire.5"}],
                                                "bestaccessright": {"@classid": "OPEN"},
                                                "creator": [{"$": "M. Researcher"}],
                                                "description": {"$": "OpenAIRE boiler paper."},
                                            }
                                        }
                                    }
                                }
                            ]
                        }
                    }
                },
            )

        if "oai.university.edu" in url:
            oai_xml = """<?xml version="1.0" encoding="UTF-8"?>
            <OAI-PMH xmlns="http://www.openarchives.org/OAI/2.0/"
                     xmlns:oai_dc="http://www.openarchives.org/OAI/2.0/oai_dc/"
                     xmlns:dc="http://purl.org/dc/elements/1.1/">
              <ListRecords>
                <record>
                  <metadata>
                    <oai_dc:dc>
                      <dc:title>Steam Boiler Economizer Thesis</dc:title>
                      <dc:creator>N. Karimov</dc:creator>
                      <dc:date>2023-06-01</dc:date>
                      <dc:publisher>TUIT Repository</dc:publisher>
                      <dc:language>en</dc:language>
                      <dc:identifier>https://oai.university.edu/handle/123</dc:identifier>
                      <dc:rights>CC-BY-4.0</dc:rights>
                      <dc:description>Boiler economizer efficiency study.</dc:description>
                    </oai_dc:dc>
                  </metadata>
                </record>
              </ListRecords>
            </OAI-PMH>"""
            return httpx.Response(200, text=oai_xml, headers={"content-type": "application/xml"})

        if "serpapi.com/search.json" in url:
            return httpx.Response(
                200,
                json={
                    "organic_results": [
                        {
                            "title": "Google Scholar Steam Boiler Analysis",
                            "link": "https://scholar.example.org/paper1",
                            "snippet": "Boiler thermal efficiency methods.",
                            "publication_info": {"summary": "A. Author - Energy Journal, 2023"},
                            "inline_links": {"cited_by": {"total": 42}},
                        }
                    ]
                },
            )

        return httpx.Response(404, json={"detail": f"Unmocked URL: {url}"})

    transport = httpx.MockTransport(handler)
    async with httpx.AsyncClient(transport=transport) as client:
        s2 = SemanticScholarProvider(client=client)
        s2.base_backoff_seconds = 0.01  # Fast backoff in tests

        providers = [
            OpenAlexProvider(client=client),
            CrossrefProvider(client=client),
            s2,
            CoreAPIProvider(client=client),
            ArxivProvider(client=client),
            GoogleScholarProvider(client=client),
            DOAJProvider(client=client),
            OpenAIREProvider(client=client),
            OAIPMHHarvester("https://oai.university.edu/oai", client=client),
        ]

        agent = ResearchAgent(providers=providers)
        with patch("app.services.research_providers.google_scholar.settings.SERPAPI_API_KEY", ""):
            batch = await agent.discover(
                "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari",
                category="boilers_turbines",
                languages=["ru", "en"],
                limit_per_provider=3,
            )

        # Verify deduplication removed duplicate DOI 10.1000/boiler.1
        assert batch.duplicates_removed >= 1
        dois = [c.doi for c in batch.candidates if c.doi]
        assert len(dois) == len(set(dois))

        # Verify RU-first ranking puts Russian OA paper before English papers
        assert len(batch.candidates) >= 5
        assert batch.candidates[0].language == "ru"

        # Verify Semantic Scholar 429 triggered backoff & returned rate_limited without crashing
        assert s2_attempts >= 2
        s2_statuses = [s for s in batch.provider_statuses if s["provider"] == "semantic_scholar"]
        assert s2_statuses and s2_statuses[0]["status"] == "rate_limited"

        # Verify SerpAPI returns unconfigured when key is unset
        gs_statuses = [s for s in batch.provider_statuses if s["provider"] == "google_scholar"]
        assert gs_statuses and gs_statuses[0]["status"] == "unconfigured"

        # Verify SerpAPI works cleanly when key IS configured
        with patch("app.services.research_providers.google_scholar.settings.SERPAPI_API_KEY", "test-key"):
            gs_res = await GoogleScholarProvider(client=client).search("steam boiler", language="en", limit=2)
            assert gs_res.status == "ok"
            assert len(gs_res.items) == 1
            assert gs_res.items[0].citations_count == 42


@pytest.mark.asyncio
async def test_research_agent_handles_slow_provider_timeout_gracefully() -> None:
    class SlowProvider(OpenAlexProvider):
        provider_name = "slow_mock"

        async def search(self, query: str, *, language: str | None = None, limit: int = 5):
            await asyncio.sleep(0.5)
            return await super().search(query, language=language, limit=limit)

    agent = ResearchAgent(providers=[SlowProvider()])
    batch = await agent.discover("steam boiler", languages=["en"], provider_timeout=0.05)
    assert len(batch.provider_statuses) == 1
    assert batch.provider_statuses[0]["status"] == "error"
    assert "timed out" in str(batch.provider_statuses[0]["error_message"]).lower()


def test_glossary_uzbek_unicode_okina_normalization() -> None:
    """Unicode Uzbek okina/apostrophe variants (ʻ, ʼ, ‘, ’, `) must normalize identically to ASCII '."""
    ascii_query = "Bug' qozonlarining foydali ish koeffitsiyentini oshirish usullari"
    exp_ascii = expand_query_multilingual(ascii_query)
    concepts_ascii = extract_canonical_concepts("Bug' qozonining issiqlik yo'qotishlari")

    for ch in ("ʻ", "ʼ", "‘", "’", "`"):
        variant_query = ascii_query.replace("'", ch)
        exp_variant = expand_query_multilingual(variant_query)
        assert exp_variant.detected_lang == "uz"
        assert exp_variant.ru_query == exp_ascii.ru_query
        assert exp_variant.en_query == exp_ascii.en_query

        concepts_variant = extract_canonical_concepts(
            "Bug' qozonining issiqlik yo'qotishlari".replace("'", ch)
        )
        assert concepts_variant == concepts_ascii
    assert "steam_boiler" in concepts_ascii
    assert "heat_loss" in concepts_ascii


@pytest.mark.asyncio
async def test_arxiv_provider_empty_exception_message_uses_type_name() -> None:
    """Empty exception messages such as httpx.ReadTimeout('') must record type name instead of ''."""

    def raise_empty_timeout(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("")

    async with httpx.AsyncClient(transport=httpx.MockTransport(raise_empty_timeout)) as client:
        res = await ArxivProvider(client=client).search("steam boiler", language="en", limit=3)
        assert res.status == "error"
        assert res.items == []
        assert res.error_message == "ReadTimeout"

