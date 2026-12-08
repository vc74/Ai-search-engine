"""RAG (Retrieval-Augmented Generation) service.

Pipeline:
  1. Embed the user query with the existing SentenceTransformer model
  2. Query pgvector for nearest-neighbour search_results
  3. Build a context string from retrieved results
  4. Call LLMService.summarize_results() with the context
"""
from __future__ import annotations
import logging
import numpy as np
from typing import Any

log = logging.getLogger(__name__)

_TOP_K = 5
_MIN_SIMILARITY = 0.3


class RAGService:
    def __init__(self, st_model, llm_service, db_pool=None):
        """
        st_model  : loaded SentenceTransformer instance
        llm_service: LLMService instance
        db_pool   : asyncpg pool (optional — degrades gracefully if None)
        """
        self._model = st_model
        self._llm = llm_service
        self._pool = db_pool

    def _embed(self, text: str) -> list[float]:
        vec = self._model.encode(text, normalize_embeddings=True)
        return vec.tolist()

    async def retrieve(self, query: str, top_k: int = _TOP_K) -> list[dict[str, Any]]:
        """Retrieve semantically similar past results from pgvector."""
        if self._pool is None:
            return []
        try:
            embedding = self._embed(query)
            # pgvector expects a list formatted as '[x,y,z,...]' string
            vec_str = "[" + ",".join(str(v) for v in embedding) + "]"
            rows = await self._pool.fetch(
                """
                SELECT result_title, result_url, result_description,
                       1 - (embedding <=> $1::vector) AS score
                FROM   search_results
                WHERE  embedding IS NOT NULL
                ORDER  BY embedding <=> $1::vector
                LIMIT  $2
                """,
                vec_str,
                top_k,
            )
            return [
                {
                    "result_title": r["result_title"],
                    "result_url": r["result_url"],
                    "result_description": r["result_description"],
                    "similarity_score": float(r["score"]),
                }
                for r in rows
                if r["score"] >= _MIN_SIMILARITY
            ]
        except Exception as e:
            log.warning("RAG retrieval failed: %s", e)
            return []

    async def answer(self, query: str, fresh_results: list[dict]) -> str:
        """
        Combine fresh search results with any retrieved RAG context,
        then ask the LLM to summarize.
        """
        rag_results = await self.retrieve(query)
        combined = fresh_results[:5] + [r for r in rag_results if r not in fresh_results]
        return await self._llm.summarize_results(query, combined[:8])
