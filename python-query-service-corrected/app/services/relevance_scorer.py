"""Relevance scoring: combines similarity_score and domain trust_score."""
from __future__ import annotations
from typing import Any

SIMILARITY_WEIGHT = 0.6
TRUST_WEIGHT = 0.4


def score_result(result: dict[str, Any]) -> float:
    """
    relevance_score = 0.6 * similarity_score + 0.4 * trust_score
    Both inputs clamped to [0, 1].
    """
    sim = max(0.0, min(1.0, float(result.get("similarity_score", 0.0))))
    trust = max(0.0, min(1.0, float(result.get("trust_score", 0.5))))
    return round(SIMILARITY_WEIGHT * sim + TRUST_WEIGHT * trust, 4)


def score_results(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Add or update relevance_score on every result dict (mutates in place)."""
    for r in results:
        r["relevance_score"] = score_result(r)
    return results
