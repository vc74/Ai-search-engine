"""Intent classification: informational / navigational / transactional / medical_query.

Uses LLM if available, falls back to keyword heuristics.
"""
import re
from app.services.llm_service import LLMService

_NAVIGATIONAL = re.compile(
    r"\b(site|homepage|login|sign\s*in|official|download|install|github|docs)\b", re.I
)
_TRANSACTIONAL = re.compile(
    r"\b(buy|purchase|price|cost|subscription|free\s*trial|discount|order|shop)\b", re.I
)
_MEDICAL = re.compile(
    r"\b(symptom|diagnosis|treatment|drug|medicine|disease|clinical|patient|"
    r"therapy|vaccine|dosage|side\s*effect|surgery|cancer|diabetes|blood\s*pressure)\b", re.I
)
_INFORMATIONAL = re.compile(
    r"\b(what|how|why|when|where|who|explain|define|list|compare|difference|"
    r"tutorial|guide|example|overview|introduction)\b", re.I
)


def _heuristic_intent(query: str) -> str:
    if _MEDICAL.search(query):
        return "medical_query"
    if _NAVIGATIONAL.search(query):
        return "navigational"
    if _TRANSACTIONAL.search(query):
        return "transactional"
    return "informational"


async def classify_intent(query: str, llm: LLMService | None = None) -> str:
    """Return one of: informational | navigational | transactional | medical_query"""
    if llm and llm.available():
        try:
            return await llm.classify_intent(query)
        except Exception:
            pass
    return _heuristic_intent(query)
