from __future__ import annotations


def normalize_mcp_response(ask_response: dict) -> list[dict]:
    """Convert a /v1/ask response dict into a list of ResultItem-compatible dicts.

    MCP returns camelCase fields and omits absent optional keys entirely (never null),
    so .get() with defaults is used throughout.

    Deduplication: first occurrence of each URL wins; items with empty/missing
    URLs are skipped.
    """
    results: list[dict] = []
    seen: set[str] = set()

    passages = ask_response.get("passages") or []
    sources = ask_response.get("sources") or []

    for passage in passages:
        url: str = passage.get("url", "").strip()
        if not url or url in seen:
            continue
        seen.add(url)
        results.append(
            {
                "title": passage.get("title", ""),
                "url": url,
                "description": passage.get("text", ""),
                "similarity_score": float(passage.get("score", 0.5)),
                "relevance_score": 0.0,
                "trust_score": 0.5,
                "verification_status": "candidate",
                "source_type": "mcp_web",
            }
        )

    for source in sources:
        url = source.get("url", "").strip()
        if not url or url in seen:
            continue
        seen.add(url)
        results.append(
            {
                "title": source.get("title", ""),
                "url": url,
                "description": "",
                "similarity_score": float(source.get("score", 0.5)),
                "relevance_score": 0.0,
                "trust_score": 0.5,
                "verification_status": "candidate",
                "source_type": "mcp_web",
            }
        )

    return results
