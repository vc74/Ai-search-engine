"""Post-processing of raw Go results: dedup, filter, enrich."""
from __future__ import annotations
from typing import Any


def _url_key(url: str) -> str:
    """Canonical URL for dedup — strip trailing slash and common fragments."""
    return url.rstrip("/").lower().split("#")[0].split("?")[0]


def process_results(
    raw_results: list[dict[str, Any]],
    domain_trust: dict[str, float] | None = None,
) -> list[dict[str, Any]]:
    """
    1. Remove results missing both title and URL (truly empty).
    2. Deduplicate by canonical URL (treat empty URLs as unique per domain).
    3. Enrich with trust_score from domain_trust map if available.
    4. Sort by relevance_score descending.
    """
    seen: set[str] = set()
    cleaned: list[dict[str, Any]] = []

    for r in raw_results:
        url = r.get("url") or r.get("result_url", "")
        title = r.get("title") or r.get("result_title") or r.get("domain", "")
        # Drop only if both title and URL are absent
        if not url and not title:
            continue
        # Deduplicate by URL when present; use domain as fallback dedup key
        if url:
            key = _url_key(url)
        else:
            key = "domain:" + (r.get("domain", "") or title).lower()
        if key in seen:
            continue
        seen.add(key)

        # Enrich trust score from domain registry if available
        if domain_trust:
            domain = r.get("domain", "")
            if domain and domain in domain_trust:
                r = {**r, "trust_score": domain_trust[domain]}

        cleaned.append(r)

    # Sort: relevance_score desc, then similarity_score desc
    cleaned.sort(
        key=lambda x: (
            x.get("relevance_score", x.get("similarity_score", 0)),
            x.get("similarity_score", 0),
        ),
        reverse=True,
    )
    return cleaned
