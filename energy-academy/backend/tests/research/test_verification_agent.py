"""Dimension 2 Tests — Source Verification, Crossref DOI Check, Credibility & 3-Tier Copyright Gating."""

from __future__ import annotations

import httpx
import pytest

from app.agents.verification_agent import SourceVerificationAgent, classify_copyright_mode
from app.services.research_providers.base import CandidatePublication


def _make_candidate(**overrides) -> CandidatePublication:
    base = dict(
        original_title="Повышение КПД парового котла на ТЭС",
        authors=["Петров А.В.", "Иванов И.И."],
        publication_year=2023,
        publisher="Журнал Теплоэнергетика",
        language="ru",
        doi="10.1000/verified.1",
        doi_or_url="https://doi.org/10.1000/verified.1",
        license_info="cc-by-4.0",
        is_oa=True,
        pdf_url="https://repo.energy.org/paper1.pdf",
        abstract_original="Исследование теплового баланса парового котла.",
        source_provider="openalex",
        citations_count=12,
    )
    base.update(overrides)
    return CandidatePublication(**base)


def test_classify_copyright_mode_three_tiers() -> None:
    # Tier A: Open derivative-permitting license + high credibility
    mode, need_approval, reason = classify_copyright_mode(
        is_oa=True, license_info="CC-BY-4.0", pdf_url="https://x.org/a.pdf", credibility_score=0.85
    )
    assert mode == "full_translation_permitted"
    assert need_approval is False
    assert reason is None

    # Tier A with low credibility -> escalated to needs_human_review
    mode_low, need_low, _ = classify_copyright_mode(
        is_oa=True, license_info="cc-by", pdf_url="https://x.org/a.pdf", credibility_score=0.45
    )
    assert mode_low == "needs_human_review"
    assert need_low is True

    # Tier B: OA repository with missing license -> needs_human_review
    mode_b, need_b, reason_b = classify_copyright_mode(
        is_oa=True, license_info=None, pdf_url="https://x.org/oa.pdf", credibility_score=0.80
    )
    assert mode_b == "needs_human_review"
    assert need_b is True
    assert reason_b is not None

    # Tier C: CC-BY-ND must NEVER match cc-by!
    for restricted in ("cc-by-nd", "CC-BY-NC-ND", "All-Rights-Reserved", "Copyright 2024 Elsevier", "proprietary"):
        mode_c, need_c, _ = classify_copyright_mode(
            is_oa=True, license_info=restricted, pdf_url="https://x.org/r.pdf", credibility_score=0.95
        )
        assert mode_c == "excerpt_only", f"Restricted license {restricted} must be excerpt_only"
        assert need_c is False

    # Tier C: Non-OA without open license -> excerpt_only
    mode_paywall, _, _ = classify_copyright_mode(
        is_oa=False, license_info=None, pdf_url=None, credibility_score=0.80
    )
    assert mode_paywall == "excerpt_only"


@pytest.mark.asyncio
async def test_verification_agent_crossref_doi_and_statuses() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if "api.crossref.org/works/10.1000/verified.1" in str(request.url):
            return httpx.Response(
                200,
                json={
                    "message": {
                        "DOI": "10.1000/verified.1",
                        "publisher": "Теплоэнергетика",
                        "license": [{"URL": "https://creativecommons.org/licenses/by/4.0/"}],
                    }
                },
            )
        return httpx.Response(404, json={"status": "failed"})

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        agent = SourceVerificationAgent(client=client)

        # 1. Valid DOI + CC-BY -> verified + full_translation_permitted
        res_ok = await agent.verify(_make_candidate())
        assert res_ok.doi_verified is True
        assert res_ok.verification_status == "verified"
        assert res_ok.copyright_mode == "full_translation_permitted"
        assert res_ok.credibility_score >= 0.75
        assert res_ok.needs_human_approval is False

        # 2. OA with missing license -> needs_human_review
        res_oa_nolic = await agent.verify(
            _make_candidate(doi=None, license_info=None, is_oa=True, pdf_url="https://uni.edu/p.pdf")
        )
        assert res_oa_nolic.copyright_mode == "needs_human_review"
        assert res_oa_nolic.needs_human_approval is True
        assert res_oa_nolic.verification_status == "needs_review"

        # 3. Copyrighted textbook -> excerpt_only
        res_book = await agent.verify(
            _make_candidate(
                doi=None,
                license_info="all-rights-reserved",
                is_oa=False,
                pdf_url=None,
                document_type="book",
            )
        )
        assert res_book.copyright_mode == "excerpt_only"
        assert res_book.needs_human_approval is False

        # 4. Empty title -> rejected
        res_empty = await agent.verify(_make_candidate(original_title="  ", doi=None))
        assert res_empty.verification_status == "rejected"
        assert res_empty.issues

        # 5. Implausible year (< 1850 or far future) flagged in issues
        res_year = await agent.verify(_make_candidate(publication_year=1750, doi=None))
        assert any("year" in issue.lower() for issue in res_year.issues)
        res_future = await agent.verify(_make_candidate(publication_year=2099, doi=None))
        assert any("year" in issue.lower() for issue in res_future.issues)


@pytest.mark.parametrize(
    ("license_info", "expected_mode", "expected_approval"),
    [
        ("All Rights Reserved", "excerpt_only", False),
        ("all_rights_reserved", "excerpt_only", False),
        ("CC BY-ND 4.0", "excerpt_only", False),
        ("CC_BY_ND_4.0", "excerpt_only", False),
        ("CC BY-NC-ND 4.0", "excerpt_only", False),
        ("CC BY 4.0", "full_translation_permitted", False),
        ("CC_BY_4.0", "full_translation_permitted", False),
        ("cc by-sa 4.0", "full_translation_permitted", False),
        ("Public Domain", "full_translation_permitted", False),
        ("CC_BY_SA_4.0", "full_translation_permitted", False),
    ],
)
def test_classify_copyright_mode_space_and_underscore_normalization(
    license_info: str,
    expected_mode: str,
    expected_approval: bool,
) -> None:
    """Space- and underscore-separated license strings must normalize identically to hyphenated forms."""
    mode, need_approval, reason = classify_copyright_mode(
        is_oa=True,
        license_info=license_info,
        pdf_url="https://repo.example.com/doc.pdf",
        credibility_score=0.90,
    )
    assert mode == expected_mode
    assert need_approval is expected_approval
    assert reason is None


@pytest.mark.asyncio
async def test_retrieval_blocks_pdf_download_for_oa_all_rights_reserved(tmp_path) -> None:
    """is_oa=True with 'All Rights Reserved' must classify as excerpt_only and perform 0 PDF HTTP calls."""
    from app.agents.retrieval_agent import DocumentRetrievalAgent

    http_calls = 0

    def fail_if_called(request: httpx.Request) -> httpx.Response:
        nonlocal http_calls
        http_calls += 1
        return httpx.Response(200, content=b"%PDF-1.4 forbidden", headers={"content-type": "application/pdf"})

    async with httpx.AsyncClient(transport=httpx.MockTransport(fail_if_called)) as client:
        verifier = SourceVerificationAgent(client=client, enable_live_doi_check=False)
        candidate = _make_candidate(
            doi=None,
            is_oa=True,
            license_info="All Rights Reserved",
            pdf_url="https://repo.example.com/book.pdf",
        )
        verification = await verifier.verify(candidate)
        assert verification.copyright_mode == "excerpt_only"
        assert verification.needs_human_approval is False

        retriever = DocumentRetrievalAgent(storage_dir=tmp_path, client=client)
        extracted = await retriever.retrieve_and_extract(verification)
        assert http_calls == 0
        assert extracted.retrieved_from_pdf is False
        assert extracted.local_pdf_path is None


@pytest.mark.parametrize(
    ("license_info", "is_oa", "expected_mode", "expected_approval"),
    [
        # Creative Commons No-Derivatives URLs MUST ALWAYS be excerpt_only (even when is_oa=True)
        ("https://creativecommons.org/licenses/by-nd/4.0/", True, "excerpt_only", False),
        ("https://creativecommons.org/licenses/by-nd/4.0/", False, "excerpt_only", False),
        ("https://creativecommons.org/licenses/by-nc-nd/4.0/", True, "excerpt_only", False),
        ("https://creativecommons.org/licenses/by-nc-nd/4.0/", False, "excerpt_only", False),
        ("http://creativecommons.org/licenses/by-nd/3.0/", True, "excerpt_only", False),
        ("http://creativecommons.org/licenses/by-nd/3.0/", False, "excerpt_only", False),
        # Creative Commons derivative-permitting URLs -> full_translation_permitted
        ("https://creativecommons.org/licenses/by/4.0/", True, "full_translation_permitted", False),
        ("https://creativecommons.org/licenses/by/4.0/", False, "full_translation_permitted", False),
        ("https://creativecommons.org/licenses/by-sa/4.0/", True, "full_translation_permitted", False),
        ("https://creativecommons.org/licenses/by-sa/4.0/", False, "full_translation_permitted", False),
        ("https://creativecommons.org/publicdomain/zero/1.0/", True, "full_translation_permitted", False),
        ("https://creativecommons.org/publicdomain/zero/1.0/", False, "full_translation_permitted", False),
        ("https://creativecommons.org/publicdomain/mark/1.0/", True, "full_translation_permitted", False),
        ("https://creativecommons.org/publicdomain/mark/1.0/", False, "full_translation_permitted", False),
        # Spaced-hyphen variants
        ("CC - BY - ND", True, "excerpt_only", False),
        ("CC - BY - NC - ND 4.0", True, "excerpt_only", False),
        ("CC - BY - 4.0", True, "full_translation_permitted", False),
        ("CC - BY - SA - 4.0", True, "full_translation_permitted", False),
    ],
)
def test_classify_copyright_mode_cc_urls_and_spaced_hyphens(
    license_info: str,
    is_oa: bool,
    expected_mode: str,
    expected_approval: bool,
) -> None:
    """Creative Commons URLs and spaced-hyphen license strings must classify accurately."""
    mode, need_approval, reason = classify_copyright_mode(
        is_oa=is_oa,
        license_info=license_info,
        pdf_url="https://repo.example.com/doc.pdf" if is_oa else None,
        credibility_score=0.85,
    )
    assert mode == expected_mode
    assert need_approval is expected_approval
    assert reason is None


@pytest.mark.parametrize(
    ("license_info", "is_oa", "expected_mode", "expected_approval"),
    [
        # Substring traps containing "mit" MUST NOT match MIT license
        ("Limited Access License", True, "needs_human_review", True),
        ("Limited Access License", False, "excerpt_only", False),
        ("Submitted Manuscript", True, "needs_human_review", True),
        ("Submitted Manuscript", False, "excerpt_only", False),
        # Genuine token-bounded open licenses MUST still match
        ("MIT", True, "full_translation_permitted", False),
        ("MIT License", False, "full_translation_permitted", False),
        ("Apache-2.0", True, "full_translation_permitted", False),
        ("Apache 2.0", False, "full_translation_permitted", False),
        ("CC0 1.0", False, "full_translation_permitted", False),
    ],
)
def test_classify_copyright_mode_token_boundary_no_substring_false_positives(
    license_info: str,
    is_oa: bool,
    expected_mode: str,
    expected_approval: bool,
) -> None:
    """Short license identifiers like 'mit' and 'apache' must match only at token boundaries."""
    mode, need_approval, _ = classify_copyright_mode(
        is_oa=is_oa,
        license_info=license_info,
        pdf_url="https://repo.example.com/doc.pdf" if is_oa else None,
        credibility_score=0.85,
    )
    assert mode == expected_mode
    assert need_approval is expected_approval


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "restricted_url",
    [
        "https://creativecommons.org/licenses/by-nd/4.0/",
        "https://creativecommons.org/licenses/by-nc-nd/4.0/",
        "http://creativecommons.org/licenses/by-nd/3.0/",
    ],
)
async def test_retrieval_blocks_pdf_download_for_cc_nd_urls(tmp_path, restricted_url: str) -> None:
    """OA papers with CC BY-ND / BY-NC-ND URLs must classify as excerpt_only and block PDF download."""
    from app.agents.retrieval_agent import DocumentRetrievalAgent

    http_calls = 0

    def fail_if_called(request: httpx.Request) -> httpx.Response:
        nonlocal http_calls
        http_calls += 1
        return httpx.Response(200, content=b"%PDF-1.4 forbidden", headers={"content-type": "application/pdf"})

    async with httpx.AsyncClient(transport=httpx.MockTransport(fail_if_called)) as client:
        verifier = SourceVerificationAgent(client=client, enable_live_doi_check=False)
        candidate = _make_candidate(
            doi=None,
            is_oa=True,
            license_info=restricted_url,
            pdf_url="https://repo.example.com/nd-paper.pdf",
        )
        verification = await verifier.verify(candidate)
        assert verification.copyright_mode == "excerpt_only"
        assert verification.needs_human_approval is False

        retriever = DocumentRetrievalAgent(storage_dir=tmp_path, client=client)
        extracted = await retriever.retrieve_and_extract(verification)
        assert http_calls == 0
        assert extracted.retrieved_from_pdf is False
        assert extracted.local_pdf_path is None


