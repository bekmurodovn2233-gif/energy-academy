"""Base abstractions, rate limiting, telemetry, and retry helpers for scientific literature providers."""

from __future__ import annotations

import asyncio
import hashlib
import re
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

import httpx

USER_AGENT = "EnergyEngineeringAcademy/1.0 (mailto:research@energyacademy.local)"


@dataclass
class CandidatePublication:
    """Normalized scientific publication record returned by any literature provider."""

    original_title: str
    authors: list[str]
    publication_year: int | None
    publisher: str | None
    language: str
    doi: str | None
    doi_or_url: str
    license_info: str | None
    is_oa: bool
    pdf_url: str | None
    abstract_original: str | None
    source_provider: str
    document_type: str = "paper"  # paper | book | thesis | report
    citations_count: int = 0
    relevance_score: float = 0.5
    raw_metadata: dict[str, Any] = field(default_factory=dict)

    def compute_dedup_hash(self) -> str:
        """Compute deterministic deduplication key: normalized DOI or sha256(norm_title + year)."""
        if self.doi:
            norm_doi = normalize_doi(self.doi)
            if norm_doi:
                return hashlib.sha256(f"doi:{norm_doi}".encode("utf-8")).hexdigest()
        norm_title = re.sub(r"[^a-zа-яё0-9]+", " ", self.original_title.lower()).strip()
        year_part = str(self.publication_year or "")
        return hashlib.sha256(f"title:{norm_title}|year:{year_part}".encode("utf-8")).hexdigest()


@dataclass
class ProviderSearchResult:
    """Per-provider search result with operational status and telemetry."""

    provider: str
    status: str  # ok | rate_limited | unconfigured | error
    items: list[CandidatePublication] = field(default_factory=list)
    total_available: int = 0
    latency_ms: int = 0
    error_message: str | None = None


def normalize_doi(doi: str | None) -> str | None:
    """Strip URL prefix and normalize DOI to lowercase."""
    if not doi:
        return None
    cleaned = doi.strip()
    for prefix in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:"):
        if cleaned.lower().startswith(prefix):
            cleaned = cleaned[len(prefix) :]
    cleaned = cleaned.strip().lower()
    return cleaned if cleaned.startswith("10.") else None


class AsyncTokenBucketRateLimiter:
    """Async token-bucket rate limiter per provider."""

    def __init__(self, rate_per_second: float = 5.0, capacity: int = 5) -> None:
        self.rate = max(rate_per_second, 0.1)
        self.capacity = max(capacity, 1)
        self._tokens = float(self.capacity)
        self._last_refill = time.monotonic()
        self._lock = asyncio.Lock()

    async def acquire(self) -> None:
        while True:
            wait_s = 0.0
            async with self._lock:
                now = time.monotonic()
                elapsed = max(0.0, now - self._last_refill)
                self._tokens = min(self.burst, self._tokens + elapsed * self.rate)
                self._last_refill = now
                if self._tokens >= 1.0:
                    self._tokens -= 1.0
                    return
                wait_s = (1.0 - self._tokens) / max(self.rate, 1e-6)
            await asyncio.sleep(wait_s)

class ProviderRateLimitTracker:
    """Tracks live per-provider API usage, rate-limited cooldowns, and last status."""

    def __init__(self) -> None:
        self._stats: dict[str, dict[str, Any]] = {}

    def record(
        self,
        provider: str,
        *,
        status: str,
        latency_ms: int = 0,
        retry_after_s: float | None = None,
        error: str | None = None,
    ) -> None:
        entry = self._stats.setdefault(
            provider,
            {
                "provider": provider,
                "requests_made": 0,
                "rate_limit_hits": 0,
                "last_status": "idle",
                "last_latency_ms": 0,
                "rate_limited_until": None,
                "last_error": None,
            },
        )
        entry["requests_made"] += 1
        entry["last_status"] = status
        entry["last_latency_ms"] = latency_ms
        entry["last_error"] = error
        if status == "rate_limited":
            entry["rate_limit_hits"] += 1
            entry["rate_limited_until"] = time.time() + (retry_after_s or 60.0)

    def snapshot(self) -> list[dict[str, Any]]:
        return list(self._stats.values())


# Global shared rate-limit telemetry tracker
global_rate_limit_tracker = ProviderRateLimitTracker()


class BaseProvider(ABC):
    """Abstract base class for all scientific literature API connectors."""

    provider_name: str = "base"
    max_retries: int = 2
    base_backoff_seconds: float = 0.25

    def __init__(
        self,
        *,
        client: httpx.AsyncClient | None = None,
        rate_per_second: float = 5.0,
        timeout: float = 12.0,
    ) -> None:
        self._external_client = client
        self.timeout = timeout
        self.limiter = AsyncTokenBucketRateLimiter(rate_per_second=rate_per_second)

    def _headers(self) -> dict[str, str]:
        return {"User-Agent": USER_AGENT, "Accept": "application/json"}

    async def _request_with_retry(
        self,
        url: str,
        *,
        params: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
    ) -> httpx.Response:
        """Execute HTTP GET with token-bucket rate limiting and exponential backoff for 429/5xx."""
        merged_headers = {**self._headers(), **(headers or {})}
        owns_client = self._external_client is None
        client = self._external_client or httpx.AsyncClient(timeout=self.timeout, follow_redirects=True)
        last_response: httpx.Response | None = None
        try:
            for attempt in range(self.max_retries + 1):
                await self.limiter.acquire()
                resp = await client.get(url, params=params, headers=merged_headers)
                last_response = resp
                if resp.status_code == 200:
                    return resp
                if resp.status_code in (429, 500, 502, 503, 504) and attempt < self.max_retries:
                    delay = self.base_backoff_seconds * (2**attempt)
                    await asyncio.sleep(delay)
                    continue
                return resp
            assert last_response is not None
            return last_response
        finally:
            if owns_client:
                await client.aclose()

    @abstractmethod
    async def search(
        self,
        query: str,
        *,
        language: str | None = None,
        limit: int = 5,
    ) -> ProviderSearchResult:
        """Execute a live search against the provider and return normalized publications."""
