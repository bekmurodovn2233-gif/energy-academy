"""AGENT 2 — Source Verification Agent: Bibliographic checks, live Crossref DOI verification & 3-tier copyright gating."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime, timezone

import httpx

from app.services.research_providers.base import CandidatePublication, normalize_doi
from app.services.research_providers.crossref import CrossrefProvider

DERIVATIVE_PERMITTED_LICENSES = (
    "cc-by",
    "cc-by-sa",
    "cc0",
    "public-domain",
    "cc-by-4.0",
    "cc-by-3.0",
    "cc-by-sa-4.0",
    "mit",
    "apache",
)

NO_DERIVATIVES_OR_RESTRICTED = (
    "cc-by-nd",
    "cc-by-nc-nd",
    "all-rights-reserved",
    "copyright",
    "proprietary",
)

TRUSTED_PEER_OR_UNI_MARKERS = (
    "university",
    "университет",
    "институт",
    "ieee",
    "elsevier",
    "springer",
    "mdpi",
    "wiley",
    "arxiv",
    "doaj",
    "openaire",
    "dspace",
    "journal",
    "журнал",
    "вестник",
    "теплоэнергетика",
    "энергетика",
)


@dataclass
class VerificationResult:
    """Output of Agent 2: verified metadata, credibility score, and 3-tier copyright mode."""

    candidate: CandidatePublication
    dedup_hash: str
    doi_verified: bool
    credibility_score: float
    verification_status: str  # verified | needs_review | rejected
    copyright_mode: str  # full_translation_permitted | needs_human_review | excerpt_only
    license_normalized: str | None
    needs_human_approval: bool
    approval_reason: str | None = None
    issues: list[str] = field(default_factory=list)


_CC_LICENSE_URL_RE = re.compile(
    r"creativecommons\.org/licenses/(by(?:-nc)?(?:-nd|-sa)?)(?:/|$|\s)"
)
_CC_PUBLICDOMAIN_ZERO_RE = re.compile(
    r"creativecommons\.org/publicdomain/zero(?:/|$|\s)"
)
_CC_PUBLICDOMAIN_MARK_RE = re.compile(
    r"creativecommons\.org/publicdomain/mark(?:/|$|\s)"
)


def _normalize_license_identifier(license_info: str | None) -> str:
    """Normalize raw license strings and Creative Commons URLs to canonical hyphenated tokens."""
    raw = (license_info or "").strip().lower()
    if not raw:
        return ""

    cc_match = _CC_LICENSE_URL_RE.search(raw)
    if cc_match:
        return f"cc-{cc_match.group(1)}"
    if _CC_PUBLICDOMAIN_ZERO_RE.search(raw):
        return "cc0"
    if _CC_PUBLICDOMAIN_MARK_RE.search(raw):
        return "public-domain"

    return re.sub(r"\s*[-_\s]+\s*", "-", raw)


def _matches_license_token(normalized_license: str, token: str) -> bool:
    """Return True if `token` appears in `normalized_license` at alphanumeric token boundaries."""
    return re.search(rf"(?<![a-z0-9]){re.escape(token)}(?![a-z0-9])", normalized_license) is not None


def classify_copyright_mode(
    *,
    is_oa: bool,
    license_info: str | None,
    pdf_url: str | None,
    credibility_score: float,
) -> tuple[str, bool, str | None]:
    """Determine 3-tier copyright compliance mode.

    Returns (copyright_mode, needs_human_approval, approval_reason).
    """
    lic = _normalize_license_identifier(license_info)

    # Check explicit non-derivative / copyrighted licenses first (cc-by-nd must not match cc-by!)
    if lic and any(_matches_license_token(lic, r) for r in NO_DERIVATIVES_OR_RESTRICTED):
        return (
            "excerpt_only",
            False,
            None,
        )

    # Tier A: Explicit derivative-permitting open license
    if lic and any(_matches_license_token(lic, p) for p in DERIVATIVE_PERMITTED_LICENSES):
        if credibility_score < 0.60:
            return (
                "needs_human_review",
                True,
                f"Low credibility score ({credibility_score:.2f} < 0.60) despite open license '{lic}'",
            )
        return ("full_translation_permitted", False, None)

    # Tier B: Open-access repository with missing/ambiguous license
    if is_oa:
        return (
            "needs_human_review",
            True,
            "Open-access source has unspecified or ambiguous license; human admin verification required before full translation",
        )

    # Tier C: Copyrighted / paywalled / non-OA material
    return ("excerpt_only", False, None)


class SourceVerificationAgent:
    """AGENT 2: Verifies bibliographic integrity, DOI via Crossref, credibility score, and licensing."""

    agent_name = "verification_agent"

    def __init__(
        self,
        *,
        crossref: CrossrefProvider | None = None,
        client: httpx.AsyncClient | None = None,
        enable_live_doi_check: bool = True,
    ) -> None:
        self.crossref = crossref or CrossrefProvider(client=client)
        self.enable_live_doi_check = enable_live_doi_check

    async def verify(self, candidate: CandidatePublication) -> VerificationResult:
        """Verify candidate publication and compute credibility score & 3-tier copyright mode."""
        issues: list[str] = []
        current_year = datetime.now(timezone.utc).year
        norm_doi = normalize_doi(candidate.doi)
        doi_verified = False
        cr_meta = None

        if norm_doi and self.enable_live_doi_check:
            cr_meta = await self.crossref.verify_doi(norm_doi)
            if cr_meta and cr_meta.get("verified"):
                doi_verified = True
                if not candidate.publisher and cr_meta.get("publisher"):
                    candidate.publisher = cr_meta["publisher"]
                if not candidate.publication_year and cr_meta.get("publication_year"):
                    candidate.publication_year = cr_meta["publication_year"]
                if not candidate.license_info and cr_meta.get("license_info"):
                    candidate.license_info = cr_meta["license_info"]
            else:
                issues.append(f"DOI '{norm_doi}' could not be confirmed via Crossref")
        elif norm_doi:
            # Structural DOI validity when live check disabled
            doi_verified = True

        # Bibliographic checks
        has_authors = bool(candidate.authors and any(a.strip() for a in candidate.authors))
        if not has_authors:
            issues.append("Missing author metadata")

        year_valid = bool(
            candidate.publication_year and 1850 <= candidate.publication_year <= current_year + 1
        )
        if candidate.publication_year and not year_valid:
            issues.append(f"Implausible publication year: {candidate.publication_year}")
        elif not candidate.publication_year:
            issues.append("Missing publication year")

        has_publisher = bool(candidate.publisher and candidate.publisher.strip())
        if not has_publisher:
            issues.append("Missing publisher or venue")

        pub_lower = f"{candidate.publisher or ''} {candidate.doi_or_url} {candidate.source_provider}".lower()
        is_trusted_venue = bool(
            (cr_meta and cr_meta.get("is_peer_reviewed"))
            or any(m in pub_lower for m in TRUSTED_PEER_OR_UNI_MARKERS)
        )

        has_abstract = bool(candidate.abstract_original and len(candidate.abstract_original.strip()) >= 30)

        # Credibility score (0.0 - 1.0) per architecture contract
        score = 0.0
        if doi_verified:
            score += 0.30
        if is_trusted_venue:
            score += 0.25
        if has_authors:
            score += 0.15
        if has_publisher:
            score += 0.15
        if has_abstract and year_valid:
            score += 0.15
        elif has_abstract or year_valid:
            score += 0.08
        score = round(min(1.0, score), 3)

        copyright_mode, needs_approval, approval_reason = classify_copyright_mode(
            is_oa=candidate.is_oa,
            license_info=candidate.license_info,
            pdf_url=candidate.pdf_url,
            credibility_score=score,
        )

        if not candidate.original_title.strip():
            verification_status = "rejected"
            issues.append("Empty publication title")
        elif needs_approval:
            verification_status = "needs_review"
        elif score >= 0.45:
            verification_status = "verified"
        else:
            verification_status = "needs_review"
            needs_approval = True
            approval_reason = approval_reason or f"Low credibility score ({score:.2f})"

        return VerificationResult(
            candidate=candidate,
            dedup_hash=candidate.compute_dedup_hash(),
            doi_verified=doi_verified,
            credibility_score=score,
            verification_status=verification_status,
            copyright_mode=copyright_mode,
            license_normalized=(candidate.license_info or "").strip().lower() or None,
            needs_human_approval=needs_approval,
            approval_reason=approval_reason,
            issues=issues,
        )
