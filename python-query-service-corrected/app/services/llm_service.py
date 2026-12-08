"""LLM service abstraction.

Provider selection via LLM_PROVIDER env var:
  - 'openai'  : uses openai.AsyncOpenAI (requires OPENAI_API_KEY)
  - 'local'   : uses the already-loaded sentence-transformer for extractive summary
  - unset     : auto-selects openai if key present, otherwise local

IMPORTANT: Never fabricate medical facts or citations.
"""
from __future__ import annotations
import logging
import os
from typing import Any

log = logging.getLogger(__name__)

_SYSTEM_SEARCH = (
    "You are a search assistant. Classify queries accurately. "
    "Never invent medical facts or fabricate citations."
)
_INTENT_OPTIONS = "informational, navigational, transactional, medical_query"
_SECTOR_OPTIONS = "technology, medical, both"


class LLMService:
    def __init__(self, model=None):
        """
        model: the already-loaded SentenceTransformer instance (for local mode).
        """
        self._st_model = model
        self._provider = os.getenv("LLM_PROVIDER", "auto").lower()
        self._openai_key = os.getenv("OPENAI_API_KEY", "")
        self._openai_model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self._client: Any = None

        if self._provider == "auto":
            self._provider = "openai" if self._openai_key else "local"

        if self._provider == "openai" and self._openai_key:
            try:
                import openai
                self._client = openai.AsyncOpenAI(api_key=self._openai_key)
                log.info("LLMService: using OpenAI (%s)", self._openai_model)
            except ImportError:
                log.warning("openai package not installed — falling back to local")
                self._provider = "local"
        else:
            log.info("LLMService: using local extractive mode")

    def available(self) -> bool:
        return self._provider == "openai" and self._client is not None

    # ------------------------------------------------------------------
    async def _chat(self, system: str, user: str) -> str:
        resp = await self._client.chat.completions.create(
            model=self._openai_model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            max_tokens=200,
            temperature=0,
        )
        return resp.choices[0].message.content.strip()

    # ------------------------------------------------------------------
    async def classify_intent(self, query: str) -> str:
        if not self.available():
            return _heuristic_intent(query)
        try:
            prompt = (
                f"Classify the intent of this search query into exactly one of: "
                f"{_INTENT_OPTIONS}.\n\nQuery: {query}\n\nRespond with only the label."
            )
            result = await self._chat(_SYSTEM_SEARCH, prompt)
            label = result.lower().strip().rstrip(".")
            if label in ("informational", "navigational", "transactional", "medical_query"):
                return label
        except Exception as e:
            log.warning("LLM intent classification failed: %s", e)
        return _heuristic_intent(query)

    async def classify_sector(self, query: str) -> str:
        if not self.available():
            return "both"
        try:
            prompt = (
                f"Classify this search query into exactly one of: {_SECTOR_OPTIONS}. "
                f"Use 'both' when it spans technology and medical.\n\n"
                f"Query: {query}\n\nRespond with only the label."
            )
            result = await self._chat(_SYSTEM_SEARCH, prompt)
            label = result.lower().strip().rstrip(".")
            if label in ("technology", "medical", "both"):
                return label
        except Exception as e:
            log.warning("LLM sector classification failed: %s", e)
        return "both"

    async def summarize_results(self, query: str, results: list[dict]) -> str:
        """Generate a short summary of search results. Never fabricates facts."""
        if not results:
            return "No results found for your query."

        if not self.available():
            return _extractive_summary(query, results)

        try:
            snippets = "\n".join(
                f"- {r.get('result_title','')}: {r.get('result_description','')}"
                for r in results[:5]
            )
            prompt = (
                f"Query: {query}\n\n"
                f"Top results:\n{snippets}\n\n"
                f"Write a 2-3 sentence factual summary of what these results cover. "
                f"Only use information from the provided results. "
                f"Do not add medical advice or unverified claims."
            )
            return await self._chat(_SYSTEM_SEARCH, prompt)
        except Exception as e:
            log.warning("LLM summarization failed: %s", e)
            return _extractive_summary(query, results)


# ------------------------------------------------------------------
# Local helpers
# ------------------------------------------------------------------
import re as _re

_MED_RE = _re.compile(
    r"\b(symptom|diagnosis|treatment|drug|medicine|disease|clinical|"
    r"vaccine|surgery|cancer|diabetes|heart)\b", _re.I
)
_NAV_RE = _re.compile(r"\b(site|login|download|official|github)\b", _re.I)
_TXN_RE = _re.compile(r"\b(buy|purchase|price|cost|order)\b", _re.I)


def _heuristic_intent(query: str) -> str:
    if _MED_RE.search(query):
        return "medical_query"
    if _NAV_RE.search(query):
        return "navigational"
    if _TXN_RE.search(query):
        return "transactional"
    return "informational"


def _extractive_summary(query: str, results: list[dict]) -> str:
    titles = [r.get("result_title", "") for r in results[:3] if r.get("result_title")]
    if not titles:
        return f"Found {len(results)} results for '{query}'."
    return (
        f"Found {len(results)} results for '{query}'. "
        f"Top sources include: {', '.join(titles[:3])}."
    )
