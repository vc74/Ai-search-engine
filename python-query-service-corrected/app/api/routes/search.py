"""
search.py — MCP-only search endpoint.

Every query goes directly to MCP (free-search-mcp /v1/ask).
No Go, Rust, Common Crawl, Groq, or RAG is called.
Sector classification runs for metadata only; it does not gate the MCP call.
"""
from __future__ import annotations
import logging
import time
import uuid
from fastapi import APIRouter, HTTPException, Request
from fastapi.concurrency import run_in_threadpool

from app.db.connection import get_pool
from app.schemas.search import SearchRequest, SearchResponse, SearchSummary, ResultItem
from app.services.query_normalizer import normalize_query
from app.services.intent_classifier import classify_intent
from app.mcp_search import MCPClient, mcp_web_search, MCPUnavailable

log = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1/search", tags=["search"])


def _get_mcp(request: Request) -> MCPClient | None:
    return getattr(request.app.state, "mcp", None)


def _get_json_classifier(request: Request):
    return getattr(request.app.state, "json_classifier", None)


def _get_sector_classifier(request: Request):
    return getattr(request.app.state, "sector_classifier", None)


def _get_expander(request: Request):
    return getattr(request.app.state, "knowledge_expander", None)


@router.post("", response_model=SearchResponse)
async def search(body: SearchRequest, request: Request):
    t0 = time.monotonic()
    mcp: MCPClient | None = _get_mcp(request)
    json_clf  = _get_json_classifier(request)
    sector_clf = _get_sector_classifier(request)
    expander  = _get_expander(request)

    # 1. Normalize
    normalized = normalize_query(body.query)

    # 2. Intent (heuristic only — no LLM)
    intent = await classify_intent(normalized, None)

    # 3. Sector classification — metadata only, never gates search
    json_top3_data: list[dict] | None = None
    sector_id = sector_name = sector_code = None
    sector_similarity: float | None = None
    is_known_sector: bool | None = None

    if json_clf is not None:
        try:
            jresult = await run_in_threadpool(json_clf.classify, normalized)
            json_top3_data = [
                {"rank": c.rank, "sector_id": c.sector_id, "sector_code": c.sector_code,
                 "sector_name": c.sector_name, "parent_category": c.parent_category,
                 "similarity": c.similarity}
                for c in jresult.top3
            ]
            if jresult.best:
                sector_id        = jresult.best.sector_id
                sector_name      = jresult.best.sector_name
                sector_code      = jresult.best.sector_code
                sector_similarity = jresult.best_score
                is_known_sector  = jresult.is_known
        except Exception as exc:
            log.warning("json_classifier failed (%s) — metadata unavailable", exc)

    # 4. MCP search — the only search provider
    if mcp is None or not mcp.available():
        raise HTTPException(
            status_code=503,
            detail="MCP search service is not configured or unavailable."
        )

    try:
        mcp_results = await mcp_web_search(mcp, body.query)
    except MCPUnavailable as exc:
        raise HTTPException(status_code=503, detail=f"MCP search failed: {exc}")

    elapsed_ms = int((time.monotonic() - t0) * 1000)
    search_id = str(uuid.uuid4())

    # MCP answer text (plain text or markdown from /v1/ask)
    # mcp_web_search returns normalised ResultItems; summary_text uses the
    # first passage's description when available.
    summary_text = ""
    if mcp_results:
        first_desc = mcp_results[0].get("description", "")
        if first_desc:
            summary_text = f"MCP returned {len(mcp_results)} results. Top: {first_desc[:200]}"
        else:
            summary_text = f"MCP returned {len(mcp_results)} results."
    else:
        summary_text = "MCP returned no results for this query."

    # 5. Persist to DB (best-effort)
    try:
        pool = await get_pool()
        await pool.execute(
            """INSERT INTO search_queries
               (id, user_query, normalized_query, detected_intent,
                detected_sector, processing_time_ms)
               VALUES ($1,$2,$3,$4,$5,$6) ON CONFLICT (id) DO NOTHING""",
            uuid.UUID(search_id), body.query, normalized, intent, sector_id, elapsed_ms,
        )
        for r in mcp_results[:10]:
            await pool.execute(
                """INSERT INTO search_results
                   (search_query_id, result_title, result_url, result_description,
                    sector_id, similarity_score, relevance_score,
                    verification_status, source_type)
                   VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9)""",
                uuid.UUID(search_id),
                r.get("title"), r.get("url"), r.get("description"),
                sector_id,
                r.get("similarity_score", 0.0), r.get("relevance_score", 0.0),
                r.get("verification_status", "candidate"),
                "mcp_web",
            )
    except Exception as e:
        log.warning("DB persist failed (non-fatal): %s", e)

    # 6. Persist query to queries.json
    if expander:
        try:
            await expander.expand(normalized)
        except Exception:
            pass

    # 7. Build response
    result_items = [
        ResultItem(
            title=r.get("title"),
            url=r.get("url", ""),
            description=r.get("description"),
            domain=r.get("domain"),
            similarity_score=r.get("similarity_score", 0.0),
            relevance_score=r.get("relevance_score", 0.0),
            trust_score=r.get("trust_score", 0.5),
            verification_status=r.get("verification_status", "candidate"),
            source_type="mcp_web",
        )
        for r in mcp_results
    ]

    return SearchResponse(
        search_id=search_id,
        summary=SearchSummary(
            query=body.query,
            normalized_query=normalized,
            intent=intent,
            top_sector=sector_code or "auto",
            sectors_searched=[sector_code] if sector_code else [],
            total_results=len(result_items),
            processing_time_ms=elapsed_ms,
            summary_text=summary_text,
            sector_id=sector_id,
            sector_name=sector_name,
            sector_code=sector_code,
            sector_similarity=sector_similarity,
            is_known_sector=is_known_sector,
            json_top3=json_top3_data,
        ),
        results=result_items,
    )


@router.get("/history", response_model=list[dict])
async def search_history(limit: int = 20):
    try:
        pool = await get_pool()
        rows = await pool.fetch(
            """SELECT id::text, user_query, normalized_query, detected_intent,
                      created_at, processing_time_ms
               FROM search_queries ORDER BY created_at DESC LIMIT $1""",
            limit,
        )
        return [dict(r) for r in rows]
    except Exception as e:
        log.warning("history fetch failed: %s", e)
        return []


@router.get("/{search_id}", response_model=dict)
async def get_search(search_id: str):
    try:
        pool = await get_pool()
        query_row = await pool.fetchrow(
            "SELECT * FROM search_queries WHERE id = $1", uuid.UUID(search_id))
        if not query_row:
            raise HTTPException(status_code=404, detail="Search not found")
        result_rows = await pool.fetch(
            """SELECT result_title, result_url, result_description,
                      similarity_score, relevance_score, verification_status, source_type
               FROM search_results WHERE search_query_id = $1
               ORDER BY relevance_score DESC""",
            uuid.UUID(search_id),
        )
        return {"search": dict(query_row), "results": [dict(r) for r in result_rows]}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
