from __future__ import annotations

import logging

from app.mcp_search.client import MCPClient
from app.mcp_search.normalizer import normalize_mcp_response

log = logging.getLogger(__name__)


async def mcp_web_search(client: MCPClient, query: str) -> list[dict]:
    """Call the MCP server and return normalised results.

    Propagates MCPUnavailable so the route layer can fall through to Groq.
    """
    raw = await client.ask(question=query, mode="fast")
    results = normalize_mcp_response(raw)
    log.info("mcp_web_search: got %d results for query=%r", len(results), query)
    return results
