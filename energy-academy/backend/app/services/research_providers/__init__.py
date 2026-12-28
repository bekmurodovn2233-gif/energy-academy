"""Scientific literature provider connectors package."""

from app.services.research_providers.arxiv import ArxivProvider
from app.services.research_providers.base import (
    AsyncTokenBucketRateLimiter,
    BaseProvider,
    CandidatePublication,
    ProviderRateLimitTracker,
    ProviderSearchResult,
    global_rate_limit_tracker,
    normalize_doi,
)
from app.services.research_providers.core_api import CoreAPIProvider
from app.services.research_providers.crossref import CrossrefProvider
from app.services.research_providers.google_scholar import GoogleScholarProvider
from app.services.research_providers.openalex import OpenAlexProvider
from app.services.research_providers.repositories import (
    DOAJProvider,
    OAIPMHHarvester,
    OpenAIREProvider,
)
from app.services.research_providers.semantic_scholar import SemanticScholarProvider

__all__ = [
    "ArxivProvider",
    "AsyncTokenBucketRateLimiter",
    "BaseProvider",
    "CandidatePublication",
    "CoreAPIProvider",
    "CrossrefProvider",
    "DOAJProvider",
    "GoogleScholarProvider",
    "OAIPMHHarvester",
    "OpenAIREProvider",
    "OpenAlexProvider",
    "ProviderRateLimitTracker",
    "ProviderSearchResult",
    "SemanticScholarProvider",
    "global_rate_limit_tracker",
    "normalize_doi",
]
