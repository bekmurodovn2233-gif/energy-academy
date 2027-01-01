"""384-dim L2-normalized dense vector encoder (Gemini text-embedding-004 + deterministic local fallback)."""

from __future__ import annotations

import hashlib
import re

import httpx
import numpy as np

from app.core.config import settings
from app.core.rate_limit import embedding_cache
from app.services.glossary_ru_uz import extract_canonical_concepts

EMBEDDING_DIM = 384
GEMINI_EMBED_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/text-embedding-004:embedContent"
)


def _hash_bucket(token: str, dim: int = EMBEDDING_DIM) -> tuple[int, float]:
    """Deterministically map a token to a vector index and sign using SHA-256."""
    digest = hashlib.sha256(token.encode("utf-8")).digest()
    idx = int.from_bytes(digest[:4], "little") % dim
    sign = 1.0 if (digest[4] & 1) == 0 else -1.0
    return idx, sign


def embed_text_local(text: str, dim: int = EMBEDDING_DIM) -> list[float]:
    """Produce a deterministic L2-normalized 384-dim multilingual dense vector in numpy.

    Combines word tokens, character 3-4 grams, and cross-lingual engineering concept tags
    so Uzbek, Russian, and English queries on the same engineering topic align closely in cosine space.
    """
    vec = np.zeros(dim, dtype=np.float32)
    normalized = (
        (text or "")
        .lower()
        .replace("‘", "'")
        .replace("’", "'")
        .replace("ʻ", "'")
        .replace("`", "'")
    )
    normalized = re.sub(r"\s+", " ", normalized).strip()
    if not normalized:
        vec[0] = 1.0
        return vec.tolist()

    # 1. Word tokens (weight 2.0)
    words = re.findall(r"[a-zа-яё0-9']{2,}", normalized)
    for word in words:
        idx, sign = _hash_bucket(f"w:{word}", dim)
        vec[idx] += sign * 2.0
        # Character 3-grams for morphological similarity across inflections
        if len(word) >= 4:
            for i in range(len(word) - 2):
                gram = word[i : i + 3]
                g_idx, g_sign = _hash_bucket(f"c3:{gram}", dim)
                vec[g_idx] += g_sign * 0.5

    # 2. Word bigrams (weight 1.5)
    for i in range(len(words) - 1):
        idx, sign = _hash_bucket(f"bg:{words[i]}_{words[i + 1]}", dim)
        vec[idx] += sign * 1.5

    # 3. Cross-lingual canonical engineering concepts (high weight 4.0)
    concepts = extract_canonical_concepts(normalized)
    for concept in concepts:
        for salt in ("0", "1", "2"):
            idx, sign = _hash_bucket(f"concept:{concept}:{salt}", dim)
            vec[idx] += sign * 4.0

    norm = float(np.linalg.norm(vec))
    if norm <= 1e-12:
        vec[0] = 1.0
    else:
        vec /= norm
    return [float(x) for x in vec.tolist()]


async def embed_text(
    text: str,
    *,
    client: httpx.AsyncClient | None = None,
) -> list[float]:
    """Generate a 384-dim L2-normalized embedding via Gemini API when configured, else local encoder."""
    api_key = settings.GEMINI_API_KEY.strip()
    cache_key = hashlib.sha256(
        f"{'gemini' if api_key else 'local'}:{(text or '')[:8000]}".encode("utf-8")
    ).hexdigest()
    cached = embedding_cache.get(cache_key)
    if cached is not None:
        return list(cached)

    if not api_key:
        vec = embed_text_local(text)
        embedding_cache.set(cache_key, vec)
        return vec

    payload = {
        "model": "models/text-embedding-004",
        "content": {"parts": [{"text": text[:8000]}]},
        "outputDimensionality": EMBEDDING_DIM,
    }
    try:
        owns_client = client is None
        http = client or httpx.AsyncClient(timeout=15.0)
        try:
            resp = await http.post(
                GEMINI_EMBED_URL,
                params={"key": api_key},
                json=payload,
            )
            resp.raise_for_status()
            values = resp.json().get("embedding", {}).get("values", [])
            if len(values) == EMBEDDING_DIM:
                arr = np.asarray(values, dtype=np.float32)
                norm = float(np.linalg.norm(arr))
                if norm > 1e-12:
                    arr /= norm
                vec = [float(x) for x in arr.tolist()]
                embedding_cache.set(cache_key, vec)
                return vec
        finally:
            if owns_client:
                await http.aclose()
    except Exception:
        pass

    vec = embed_text_local(text)
    embedding_cache.set(cache_key, vec)
    return vec
