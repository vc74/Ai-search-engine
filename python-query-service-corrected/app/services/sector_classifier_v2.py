"""
sector_classifier_v2.py
───────────────────────
Embedding-based sector classifier backed by the 200-sector pgvector index
built in Phase 2B.

Design decisions
────────────────
1.  ONE model instance.
    The SentenceTransformer is loaded once at startup (app/main.py) and
    passed in.  This module never imports or instantiates SentenceTransformer.

2.  Exact encode settings as the Phase 2B seed script.
    seed_200_sectors_and_embeddings.py:
        model.encode(texts, normalize_embeddings=True, ...)
    We use the same call signature for every query embedding so that cosine
    distances are computed in the same vector space.

3.  Aggregation across representative queries.
    Each sector has 10 representative queries in sector_queries.  Fetching
    the top-K closest rows and picking the first hit would let a single
    outlier query dominate.  Instead we:
      a. Retrieve the top N closest rows (default 30 — covers ~3 sectors
         fully, keeps DB transfer small).
      b. For each candidate sector, record the similarity of its single
         BEST-matching query (max aggregation, not mean).
      c. Rank sectors by that best-match similarity.
    Max aggregation is the right choice here: a sector is relevant if ANY
    of its representative queries is a close match, not only if all of them
    are.  Mean aggregation penalises broad sectors unfairly.

4.  Confidence ≠ raw cosine similarity.
    Cosine similarity between BGE unit vectors has a natural floor well
    above 0 for unrelated English sentences (empirically ~0.25-0.40 for
    random cross-domain pairs).  We therefore:
      • Apply a configurable threshold (default 0.45, same as the existing
        TopicClassifier) to decide "known vs unknown".
      • Report the raw best-match cosine similarity so callers can inspect
        it, but do NOT scale it to [0,1] or call it a probability.

5.  CPU-bound encoding.
    model.encode() is synchronous and CPU-bound.  Callers MUST run it via
    asyncio.get_event_loop().run_in_executor or FastAPI's run_in_threadpool
    to avoid blocking the event loop.  A helper async function
    `classify_sector_async` wraps this automatically.

6.  pgvector codec.
    We pass the query vector as a plain Python list.  asyncpg with the
    pgvector codec registered (via register_vector) accepts list[float]
    directly for a `vector` parameter.  If the codec is not registered the
    pool falls back to the '[x,y,z]' string cast used by RAGService —
    both work; the codec path is cleaner and avoids string formatting.
    We handle both cases transparently.

Public API
──────────
    SectorMatch          — dataclass returned by the classifier
    SectorClassifierV2   — the classifier class (holds model ref + settings)
    classify_sector_async— top-level coroutine convenience wrapper
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any

import asyncpg
import numpy as np
from fastapi.concurrency import run_in_threadpool

log = logging.getLogger(__name__)

# ── Defaults (overridable via constructor) ────────────────────────────────────
DEFAULT_THRESHOLD: float = 0.45   # below this → is_known = False
DEFAULT_FETCH_K:   int   = 30     # rows pulled from DB per query
                                  # 30 rows ≈ top-3 sectors × 10 queries each


# ─────────────────────────────────────────────────────────────────────────────
# Result types
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class SectorCandidate:
    """One sector with the similarity score of its best-matching query."""
    sector_id:   int
    sector_name: str
    sector_code: str
    best_similarity: float          # cosine similarity of closest matching query
    matching_query:  str            # the representative query that matched best


@dataclass
class SectorMatch:
    """
    Result returned by SectorClassifierV2.classify().

    Fields
    ──────
    sector_id        int   — primary key in sectors table (None if unknown)
    sector_name      str   — e.g. "Artificial Intelligence & Machine Learning"
    sector_code      str   — e.g. "AIML"
    similarity       float — cosine similarity of the best-matching representative query
    is_known         bool  — True  → route through the normal search pipeline
                             False → query is out-of-scope; handle as out-of-scope
    top_candidates   list  — full ranked list of SectorCandidate (for debugging /
                             explainability; never used for routing decisions)
    """
    sector_id:      int | None
    sector_name:    str
    sector_code:    str
    similarity:     float
    is_known:       bool
    top_candidates: list[SectorCandidate] = field(default_factory=list)


# ─────────────────────────────────────────────────────────────────────────────
# SQL
# ─────────────────────────────────────────────────────────────────────────────

_SQL = """
SELECT
    sq.sector_id,
    s.sector_name,
    s.sector_code,
    sq.query_text,
    1.0 - (sq.embedding <=> $1::vector) AS similarity
FROM  sector_queries sq
JOIN  sectors        s  ON s.id = sq.sector_id
WHERE sq.embedding IS NOT NULL
ORDER BY sq.embedding <=> $1::vector
LIMIT $2;
"""
# Notes:
#  • $1 is the query vector, cast to ::vector for the <=> cosine-distance operator.
#  • $2 is FETCH_K — we over-fetch so the aggregation step sees multiple sectors.
#  • The JOIN is cheap: sectors has at most 200 rows and is PK-indexed.
#  • No WHERE filter on sector_id — we let the vector index rank freely so an
#    unexpected cross-sector match is visible in top_candidates.


# ─────────────────────────────────────────────────────────────────────────────
# Classifier
# ─────────────────────────────────────────────────────────────────────────────

class SectorClassifierV2:
    """
    Embedding-based sector classifier.

    Parameters
    ──────────
    model      : loaded SentenceTransformer instance (from app.state)
    pool       : asyncpg.Pool  (from app.state.db_pool or db.connection.get_pool())
    threshold  : cosine similarity threshold below which a query is "unknown"
    fetch_k    : number of DB rows to retrieve per classification call
    """

    def __init__(
        self,
        model: Any,
        pool: asyncpg.Pool | None,
        threshold: float = DEFAULT_THRESHOLD,
        fetch_k: int = DEFAULT_FETCH_K,
    ) -> None:
        self._model     = model
        self._pool      = pool
        self._threshold = threshold
        self._fetch_k   = fetch_k

    # ── Embedding ─────────────────────────────────────────────────────────────

    def _embed(self, text: str) -> list[float]:
        """
        Encode one query text with the same settings as the Phase 2B seed script:
            normalize_embeddings=True  → unit-length L2-normalised vector
        Returns a plain Python list[float] (384 elements for BGE-small-en-v1.5).

        This method is synchronous / CPU-bound — always call it off the event
        loop (see classify_async below).
        """
        vec: np.ndarray = self._model.encode(
            text,
            normalize_embeddings=True,  # MUST match seed script — do not change
            convert_to_numpy=True,
        )
        return vec.tolist()

    # ── DB query ──────────────────────────────────────────────────────────────

    async def _query_db(self, embedding: list[float]) -> list[asyncpg.Record]:
        """
        Run the pgvector cosine-distance query and return raw DB records.
        Passes the embedding as a '[x,y,z,...]' string literal — identical to
        the pattern used by RAGService, which works without register_vector.
        This avoids a dependency on the pgvector asyncpg codec being registered
        on the pool.
        """
        vec_str = "[" + ",".join(f"{v:.8f}" for v in embedding) + "]"
        try:
            rows = await self._pool.fetch(_SQL, vec_str, self._fetch_k)
            return rows
        except Exception as exc:
            log.error("sector_classifier_v2: DB query failed: %s", exc)
            raise

    # ── Aggregation ───────────────────────────────────────────────────────────

    @staticmethod
    def _aggregate(rows: list[asyncpg.Record]) -> list[SectorCandidate]:
        """
        Group DB rows by sector and keep the highest similarity per sector
        (max aggregation — a sector is relevant if ANY representative query
        matches closely, not only if the average does).

        Returns a list of SectorCandidate sorted best-first.
        """
        best: dict[int, SectorCandidate] = {}

        for row in rows:
            sid        = int(row["sector_id"])
            similarity = float(row["similarity"])

            if sid not in best or similarity > best[sid].best_similarity:
                best[sid] = SectorCandidate(
                    sector_id       = sid,
                    sector_name     = row["sector_name"],
                    sector_code     = row["sector_code"],
                    best_similarity = similarity,
                    matching_query  = row["query_text"],
                )

        return sorted(best.values(), key=lambda c: c.best_similarity, reverse=True)

    # ── Public synchronous classify (CPU-bound, call off event loop) ──────────

    def classify_sync(self, normalized_query: str) -> tuple[list[float], str]:
        """
        Encode the query synchronously.
        Returns (embedding: list[float], text: str) — the text is returned
        unchanged so the caller has the original string for logging.

        Separated from the DB call so the CPU work can be done in a thread
        pool while the event loop remains free for other requests.
        """
        embedding = self._embed(normalized_query)
        return embedding, normalized_query

    # ── Public async classify ─────────────────────────────────────────────────

    async def classify(self, normalized_query: str) -> SectorMatch:
        """
        Full async classification pipeline:
          1. Encode the query in a thread pool (CPU-bound).
          2. Query pgvector for top-K closest representative queries.
          3. Aggregate by sector (max similarity).
          4. Apply threshold → is_known.
          5. Return SectorMatch.

        Parameters
        ──────────
        normalized_query : already-normalized query string (output of
                           query_normalizer.normalize_query).  Normalization
                           does not need to match the seed script — the seed
                           script used raw query_text from the JSON artifact,
                           NOT the normalizer.  The embedding space handles
                           surface-form variation.

        Returns
        ───────
        SectorMatch — always returns a value, never raises on empty results.
        If the DB returns no rows, is_known = False.
        """
        if not normalized_query or not normalized_query.strip():
            return SectorMatch(
                sector_id      = None,
                sector_name    = "unknown",
                sector_code    = "UNKN",
                similarity     = 0.0,
                is_known       = False,
                top_candidates = [],
            )

        # Pool unavailable — cannot classify via DB
        if self._pool is None:
            log.warning("sector_classifier_v2: DB pool unavailable — returning unknown")
            return SectorMatch(
                sector_id      = None,
                sector_name    = "unknown",
                sector_code    = "UNKN",
                similarity     = 0.0,
                is_known       = False,
                top_candidates = [],
            )

        # Step 1: encode (CPU-bound → thread pool)
        embedding, _ = await run_in_threadpool(
            self.classify_sync, normalized_query
        )

        # Step 2: DB cosine search
        rows = await self._query_db(embedding)

        if not rows:
            log.warning("sector_classifier_v2: DB returned 0 rows for query=%r", normalized_query)
            return SectorMatch(
                sector_id      = None,
                sector_name    = "unknown",
                sector_code    = "UNKN",
                similarity     = 0.0,
                is_known       = False,
                top_candidates = [],
            )

        # Step 3: aggregate by sector
        candidates = self._aggregate(rows)

        # Step 4: pick best sector, apply threshold
        best = candidates[0]
        is_known = best.best_similarity >= self._threshold

        log.debug(
            "sector_classifier_v2: query=%r → sector=%s (%s) sim=%.4f known=%s",
            normalized_query, best.sector_code, best.sector_name,
            best.best_similarity, is_known,
        )

        return SectorMatch(
            sector_id      = best.sector_id,
            sector_name    = best.sector_name,
            sector_code    = best.sector_code,
            similarity     = round(best.best_similarity, 6),
            is_known       = is_known,
            top_candidates = candidates,   # full ranked list, for debugging
        )


# ─────────────────────────────────────────────────────────────────────────────
# Module-level convenience wrapper
# ─────────────────────────────────────────────────────────────────────────────

async def classify_sector_async(
    normalized_query: str,
    model: Any,
    pool: asyncpg.Pool | None,
    threshold: float = DEFAULT_THRESHOLD,
    fetch_k: int = DEFAULT_FETCH_K,
) -> SectorMatch:
    """
    Stateless convenience function for one-off calls.
    Prefer using SectorClassifierV2 as a singleton (stored on app.state)
    to avoid instantiating a new object per request.

    Example
    ───────
        match = await classify_sector_async(
            normalized_query = "how to fine-tune a transformer on custom data",
            model  = request.app.state.sector_classifier._model,
            pool   = await get_pool(),
        )
        if match.is_known:
            # route to Go with match.sector_code
        else:
            # handle as out-of-scope
    """
    classifier = SectorClassifierV2(model, pool, threshold, fetch_k)
    return await classifier.classify(normalized_query)
