"""Main search endpoint — the full pipeline:
normalize → classify → Go → process → score → summarize → persist → return.

Phase 2C additions:
  • 200-sector embedding classifier runs before Go dispatch.
  • Queries below the similarity threshold are routed to Groq fallback.
  • Fine-grained sector metadata is added to SearchSummary.
  • The existing coarse sector value sent to Go is preserved unchanged.
"""
from __future__ import annotations
import logging
import time
import uuid
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.concurrency import run_in_threadpool

from app.api.deps import get_pipeline, get_orchestrator, get_discovery
from app.db.connection import get_pool
from app.schemas.search import SearchRequest, SearchResponse, SearchSummary, ResultItem
from app.services.query_normalizer import normalize_query
from app.services.intent_classifier import classify_intent
from app.services.sector_classifier import classify_sector
from app.services.result_processor import process_results
from app.services.relevance_scorer import score_results
from app.services.orchestrator_client import OrchestratorError
from app.services.groq_service import GroqService, GroqUnavailable
from app.mcp_search import MCPClient, mcp_web_search, MCPUnavailable

log = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1/search", tags=["search"])


def _get_llm(request: Request):
    return getattr(request.app.state, "llm", None)


def _get_rag(request: Request):
    return getattr(request.app.state, "rag", None)


def _get_sector_classifier(request: Request):
    return getattr(request.app.state, "sector_classifier", None)


def _get_json_classifier(request: Request):
    return getattr(request.app.state, "json_classifier", None)


def _get_groq(request: Request) -> GroqService | None:
    return getattr(request.app.state, "groq", None)


def _get_mcp(request: Request) -> MCPClient | None:
    return getattr(request.app.state, "mcp", None)


def _get_expander(request: Request):
    return getattr(request.app.state, "knowledge_expander", None)


@router.post("", response_model=SearchResponse)
async def search(body: SearchRequest, request: Request,
                 pipeline=Depends(get_pipeline),
                 orchestrator=Depends(get_orchestrator)):
    t0 = time.monotonic()
    llm           = _get_llm(request)
    rag           = _get_rag(request)
    sector_clf    = _get_sector_classifier(request)
    json_clf      = _get_json_classifier(request)
    groq: GroqService | None = _get_groq(request)
    mcp: MCPClient | None = _get_mcp(request)
    expander      = _get_expander(request)

    # 1. Normalize
    normalized = normalize_query(body.query)

    # 2. Classify intent (unchanged)
    intent = await classify_intent(normalized, llm)

    # 3a. JSON classifier — top-3 matches + is_known decision (tensor, in-memory, fast)
    json_top3_data: list[dict] | None = None
    json_is_known: bool | None = None
    if json_clf is not None:
        try:
            jresult = await run_in_threadpool(json_clf.classify, normalized)
            json_top3_data = [
                {
                    "rank":             c.rank,
                    "sector_id":        c.sector_id,
                    "sector_code":      c.sector_code,
                    "sector_name":      c.sector_name,
                    "parent_category":  c.parent_category,
                    "similarity":       c.similarity,
                }
                for c in jresult.top3
            ]
            json_is_known = jresult.is_known
            log.debug(
                "json_classifier: query=%r best=%.4f is_known=%s sector=%s",
                normalized[:60], jresult.best_score, json_is_known,
                jresult.best.sector_code if jresult.best else "—",
            )
        except Exception as jce:
            log.warning("json_classifier failed (%s) — continuing", jce)

    # 3b. pgvector DB classifier (SectorClassifierV2) — used when JSON clf unavailable
    sector_match = None
    if sector_clf is not None:
        try:
            sector_match = await sector_clf.classify(normalized)
        except Exception as clf_err:
            log.warning("sector_classifier_v2 failed (%s) — falling back to coarse classifier", clf_err)

    # 3c. Decide routing: JSON classifier takes precedence when available
    #     Both classifiers agree on the go/no-go decision when present.
    if json_is_known is not None:
        routing_is_known = json_is_known
        routing_similarity = jresult.best_score if jresult.top3 else 0.0
        routing_sector_code = jresult.best.sector_code if jresult.best else "UNKN"
        routing_sector_name = jresult.best.sector_name if jresult.best else "unknown"
        routing_sector_id   = jresult.best.sector_id   if jresult.best else None
    elif sector_match is not None:
        routing_is_known    = sector_match.is_known
        routing_similarity  = sector_match.similarity
        routing_sector_code = sector_match.sector_code
        routing_sector_name = sector_match.sector_name
        routing_sector_id   = sector_match.sector_id
    else:
        routing_is_known = True   # no classifier available → let Go handle it
        routing_similarity  = 0.0
        routing_sector_code = None
        routing_sector_name = None
        routing_sector_id   = None

    # 4. Out-of-scope → Groq fallback path
    if not routing_is_known:
        search_id  = str(uuid.uuid4())
        elapsed_ms = int((time.monotonic() - t0) * 1000)
        groq_answer: str | None = None
        groq_error: str | None  = None
        expansion: dict | None  = None

        if groq and groq.available():
            try:
                result      = await groq.answer(body.query)
                groq_answer = result.answer
                log.info(
                    "Groq answered out-of-scope query — model=%s tokens=%d+%d",
                    result.model, result.prompt_tokens, result.completion_tokens,
                )
                # Persist query + maybe create new sector (best-effort, non-blocking)
                if expander:
                    try:
                        expansion = await expander.expand(normalized, groq, json_clf)
                        log.info("KnowledgeExpander: %s", expansion)
                    except Exception as exp_err:
                        log.warning("KnowledgeExpander failed (non-fatal): %s", exp_err)
            except GroqUnavailable as exc:
                groq_error  = str(exc)
                groq_answer = None
                log.warning("Groq fallback failed: %s", exc)
        else:
            groq_error = "Groq is not configured (GROQ_API_KEY not set)"
            log.info("Groq fallback not available for out-of-scope query")

        summary_text = groq_answer or (
            f"This query is outside the recognised search domains "
            f"(similarity {routing_similarity:.3f} < threshold). "
            + (f"Groq error: {groq_error}" if groq_error else "")
        )

        return SearchResponse(
            search_id   = search_id,
            groq_answer = groq_answer,
            expansion   = expansion,
            summary     = SearchSummary(
                query                = body.query,
                normalized_query     = normalized,
                intent               = intent,
                top_sector           = "unknown",
                sectors_searched     = [],
                total_results        = 0,
                processing_time_ms   = elapsed_ms,
                summary_text         = summary_text,
                sector_id            = routing_sector_id,
                sector_name          = routing_sector_name,
                sector_code          = routing_sector_code,
                sector_similarity    = routing_similarity,
                is_known_sector      = False,
                json_top3            = json_top3_data,
            ),
            results = [],
        )

    # 5. Coarse sector for Go (existing contract — technology | medical | both)
    #    We keep this field exactly as before so Go sees no breaking change.
    resolved_sector = classify_sector(
        normalized, body.sector,
        classifier=getattr(pipeline, "classifier", None),
    )

    # 6. Embedding-based topic analysis (existing pipeline — CPU bound)
    analysis = await run_in_threadpool(pipeline.analyze, body.query)

    # 7. Send to Go orchestrator (payload contract unchanged)
    go_payload = {
        "query_id":        str(uuid.uuid4()),
        "query":           body.query,
        "normalized_query": normalized,
        "intent":          intent,
        "sector":          resolved_sector,
        "category":        analysis.topic,
        "filters":         body.filters,
    }
    try:
        go_response = await orchestrator.search_v2(go_payload)
    except OrchestratorError as e:
        log.warning("Go orchestrator error: %s", e)
        go_response = {"results": [], "metadata": {}}

    raw_results = go_response.get("results") or []

    # Normalise Go field names to Python-expected names
    for r in raw_results:
        if "result_title" in r and "title" not in r:
            r["title"] = r.get("result_title")
        if "result_url" in r and "url" not in r:
            r["url"] = r.get("result_url")
        if "result_description" in r and "description" not in r:
            r["description"] = r.get("result_description")
        if "similarity_score" not in r:
            r["similarity_score"] = r.get("score", 0.5)
    metadata = go_response.get("metadata", {})

    # 8. Score + process
    scored    = score_results(raw_results)
    processed = process_results(scored)

    # 9. LLM / RAG summary
    summary_text = ""
    if rag:
        summary_text = await rag.answer(normalized, processed)
    elif llm:
        summary_text = await llm.summarize_results(normalized, processed)

    # 9b. No useful Go results → MCP web search first, then Groq fallback
    # "No useful results" means either nothing was returned, or every result
    # is a domain-only stub (empty url AND empty description) — Go/Rust
    # currently return domain names as titles with no url or description.
    def _no_useful_results(results: list) -> bool:
        if not results:
            return True
        return all(not r.get("url") and not r.get("description") for r in results)

    groq_answer_fallback: str | None = None
    expansion_fallback:   dict | None = None

    # 7.5. MCP web-search fallback (free-search-mcp) — runs BEFORE Groq.
    #     Fires only when Go/Rust produced no useful results. If MCP returns
    #     results, they replace the useless ones and the summary is
    #     regenerated; Groq is then skipped for this request.
    mcp_used = False
    if _no_useful_results(processed) and mcp and mcp.available():
        try:
            mcp_results = await mcp_web_search(mcp, body.query)
            if mcp_results:
                processed = mcp_results
                mcp_used  = True
                if rag:
                    summary_text = await rag.answer(normalized, processed)
                elif llm:
                    summary_text = await llm.summarize_results(normalized, processed)
                log.info(
                    "MCP web search answered query with %d results — Groq skipped",
                    len(mcp_results),
                )
            else:
                log.info("MCP web search returned no results — falling through to Groq")
        except MCPUnavailable as exc:
            log.warning("MCP web search unavailable: %s — falling through to Groq", exc)

    # 9c. Empty/unusable Go results AND MCP not used → Groq fallback
    if not mcp_used and _no_useful_results(processed) and groq and groq.available():
        try:
            fb_result         = await groq.answer(body.query)
            groq_answer_fallback = fb_result.answer
            summary_text      = groq_answer_fallback
            log.info("Groq answered empty-results query — model=%s", fb_result.model)
            if expander:
                try:
                    expansion_fallback = await expander.expand(normalized, groq, json_clf)
                except Exception as exp_err:
                    log.warning("KnowledgeExpander (empty-results) failed: %s", exp_err)
        except GroqUnavailable as exc:
            log.info("Groq empty-results fallback unavailable: %s", exc)

    elapsed_ms = int((time.monotonic() - t0) * 1000)
    search_id  = go_payload["query_id"]

    # 10. Persist to DB (best-effort — don't fail the request if DB is down)
    try:
        pool = await get_pool()
        # Resolve coarse sector FK (existing logic unchanged)
        sector_id_fk = None
        if resolved_sector not in ("both", "auto"):
            sector_code_fk = "TECH" if resolved_sector == "technology" else "MED"
            row = await pool.fetchrow(
                "SELECT id FROM sectors WHERE UPPER(sector_code) = $1",
                sector_code_fk,
            )
            if row:
                sector_id_fk = row["id"]

        await pool.execute(
            """
            INSERT INTO search_queries
              (id, user_query, normalized_query, detected_intent,
               detected_sector, processing_time_ms)
            VALUES ($1, $2, $3, $4, $5, $6)
            ON CONFLICT (id) DO NOTHING
            """,
            uuid.UUID(search_id), body.query, normalized,
            intent, sector_id_fk, elapsed_ms,
        )
        for r in processed[:10]:
            await pool.execute(
                """
                INSERT INTO search_results
                  (search_query_id, result_title, result_url,
                   result_description, sector_id, similarity_score,
                   relevance_score, verification_status, source_type)
                VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9)
                """,
                uuid.UUID(search_id),
                r.get("title") or r.get("result_title"),
                r.get("url") or r.get("result_url"),
                r.get("description") or r.get("result_description"),
                sector_id_fk,
                r.get("similarity_score", 0.0),
                r.get("relevance_score", 0.0),
                r.get("verification_status", "candidate"),
                r.get("source_type", "common_crawl"),
            )
    except Exception as e:
        log.warning("DB persist failed (non-fatal): %s", e)

    # 11. Build response — Phase 2C metadata added to summary; schema is additive
    result_items = [
        ResultItem(
            title=r.get("title") or r.get("result_title"),
            url=r.get("url") or r.get("result_url", ""),
            description=r.get("description") or r.get("result_description"),
            domain=r.get("domain"),
            sector=r.get("sector", resolved_sector),
            similarity_score=r.get("similarity_score", 0.0),
            relevance_score=r.get("relevance_score", 0.0),
            trust_score=r.get("trust_score", 0.5),
            verification_status=r.get("verification_status", "candidate"),
            source_type=r.get("source_type", "common_crawl"),
        )
        for r in processed
    ]

    sectors_searched = (
        ["technology", "medical"] if resolved_sector == "both"
        else [resolved_sector]
    )

    return SearchResponse(
        search_id = search_id,
        groq_answer = groq_answer_fallback,
        expansion   = expansion_fallback,
        summary   = SearchSummary(
            query              = body.query,
            normalized_query   = normalized,
            intent             = intent,
            top_sector         = resolved_sector,
            sectors_searched   = sectors_searched,
            total_results      = len(result_items),
            processing_time_ms = elapsed_ms,
            summary_text       = summary_text,
            # Phase 2C fields — present when classifier ran successfully
            sector_id          = routing_sector_id,
            sector_name        = routing_sector_name,
            sector_code        = routing_sector_code,
            sector_similarity  = routing_similarity,
            is_known_sector    = routing_is_known,
            json_top3          = json_top3_data,
        ),
        results = result_items,
    )


@router.get("/history", response_model=list[dict])
async def search_history(limit: int = 20):
    """Return the most recent search queries from DB."""
    try:
        pool = await get_pool()
        rows = await pool.fetch(
            """
            SELECT id::text, user_query, normalized_query, detected_intent,
                   created_at, processing_time_ms
            FROM   search_queries
            ORDER  BY created_at DESC
            LIMIT  $1
            """,
            limit,
        )
        return [dict(r) for r in rows]
    except Exception as e:
        log.warning("history fetch failed: %s", e)
        return []


@router.get("/{search_id}", response_model=dict)
async def get_search(search_id: str):
    """Retrieve a previous search and its results by ID."""
    try:
        pool = await get_pool()
        query_row = await pool.fetchrow(
            "SELECT * FROM search_queries WHERE id = $1",
            uuid.UUID(search_id),
        )
        if not query_row:
            raise HTTPException(status_code=404, detail="Search not found")
        result_rows = await pool.fetch(
            """
            SELECT result_title, result_url, result_description,
                   similarity_score, relevance_score, verification_status, source_type
            FROM   search_results WHERE search_query_id = $1
            ORDER  BY relevance_score DESC
            """,
            uuid.UUID(search_id),
        )
        return {
            "search": dict(query_row),
            "results": [dict(r) for r in result_rows],
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

