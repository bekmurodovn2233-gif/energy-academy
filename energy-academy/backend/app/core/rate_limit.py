"""In-memory sliding-window rate limiter and TTL cache utilities (zero external deps)."""

from __future__ import annotations

import asyncio
import time
from collections import OrderedDict, deque
from typing import Any

from fastapi import HTTPException, Request, status


class SlidingWindowRateLimiter:
    """Thread-safe async per-key sliding-window rate limiter."""

    def __init__(self, max_requests: int = 60, window_seconds: int = 60) -> None:
        self.max_requests = max(1, max_requests)
        self.window_seconds = max(1, window_seconds)
        self._buckets: dict[str, deque[float]] = {}
        self._lock = asyncio.Lock()

    async def check(self, key: str) -> None:
        now = time.monotonic()
        cutoff = now - self.window_seconds
        async with self._lock:
            bucket = self._buckets.setdefault(key, deque())
            while bucket and bucket[0] <= cutoff:
                bucket.popleft()
            if len(bucket) >= self.max_requests:
                retry_after = max(1, int(self.window_seconds - (now - bucket[0])))
                raise HTTPException(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    detail="Too many requests. Please wait a moment and try again.",
                    headers={"Retry-After": str(retry_after)},
                )
            bucket.append(now)


class TTLCache:
    """Bounded in-memory LRU + TTL cache for embeddings and literature searches."""

    def __init__(self, maxsize: int = 256, ttl_seconds: int = 1800) -> None:
        self.maxsize = max(1, maxsize)
        self.ttl_seconds = max(1, ttl_seconds)
        self._store: OrderedDict[str, tuple[float, Any]] = OrderedDict()

    def get(self, key: str) -> Any | None:
        entry = self._store.get(key)
        if entry is None:
            return None
        expires_at, value = entry
        if time.monotonic() > expires_at:
            self._store.pop(key, None)
            return None
        self._store.move_to_end(key)
        return value

    def set(self, key: str, value: Any) -> None:
        expires_at = time.monotonic() + self.ttl_seconds
        self._store[key] = (expires_at, value)
        self._store.move_to_end(key)
        while len(self._store) > self.maxsize:
            self._store.popitem(last=False)

    def clear(self) -> None:
        self._store.clear()


auth_rate_limiter = SlidingWindowRateLimiter(max_requests=25, window_seconds=60)
research_rate_limiter = SlidingWindowRateLimiter(max_requests=30, window_seconds=60)
embedding_cache = TTLCache(maxsize=512, ttl_seconds=3600)
search_cache = TTLCache(maxsize=256, ttl_seconds=1800)


async def enforce_auth_rate_limit(request: Request) -> None:
    """FastAPI dependency throttling auth endpoints per client IP."""
    client_ip = request.client.host if request.client else "unknown"
    await auth_rate_limiter.check(f"auth:{client_ip}")


async def enforce_research_rate_limit(request: Request) -> None:
    """FastAPI dependency throttling AI research/tutor endpoints per client IP."""
    client_ip = request.client.host if request.client else "unknown"
    await research_rate_limiter.check(f"research:{client_ip}")
