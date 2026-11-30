import logging
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import discovery, health, query
from app.api.routes import search as search_route
from app.api.routes import analytics as analytics_route
from app.api.routes import snapshots as snapshots_route
from app.core.config import get_settings
from app.core.logging import setup_logging
from app.data.topics import TOPIC_EXAMPLES
from app.db.connection import close_pool, get_pool
from app.services.classifier import TopicClassifier
from app.services.discovery.service import DiscoveryService
from app.mcp_search import MCPClient
from app.services.groq_service import GroqService
from app.services.json_sector_classifier import build_json_classifier
from app.services.knowledge_expander import KnowledgeExpander
from app.services.llm_service import LLMService
from app.services.orchestrator_client import OrchestratorClient
from app.services.pipeline import AnalysisPipeline
from app.services.rag_service import RAGService
from app.services.sector_classifier_v2 import SectorClassifierV2

log = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    s = get_settings()

    # Embedding model (CPU-bound, loaded once)
    log.info("Loading embedding model %s ...", s.embedding_model)
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(s.embedding_model)

    classifier = TopicClassifier(model, TOPIC_EXAMPLES, s.classify_threshold)
    http = httpx.AsyncClient(timeout=s.go_timeout_seconds)

    app.state.pipeline = AnalysisPipeline(classifier, s)
    app.state.orchestrator = OrchestratorClient(http, s)
    app.state.discovery = DiscoveryService(s)

    # LLM service (graceful if key missing)
    app.state.llm = LLMService(model=model)

    # Groq fallback service (Phase 2C)
    app.state.groq = GroqService.from_settings(s)

    # MCP web search client
    _mcp_client = MCPClient(
        base_url=s.mcp_base_url,
        token=s.mcp_token,
        timeout=s.mcp_timeout_seconds,
    )
    await _mcp_client.start()
    app.state.mcp = _mcp_client
    log.info("MCPClient ready — base_url=%s", s.mcp_base_url)

    # DB pool (graceful if DB unreachable at startup)
    try:
        pool = await get_pool()
        app.state.db_pool = pool
        log.info("PostgreSQL pool ready.")
    except Exception as e:
        log.warning("PostgreSQL unavailable at startup: %s — continuing without DB", e)
        app.state.db_pool = None

    # 200-sector embedding classifier (Phase 2C)
    app.state.sector_classifier = SectorClassifierV2(
        model=model,
        pool=app.state.db_pool,          # None-safe: classify() degrades gracefully
        threshold=s.sector_classify_threshold,
        fetch_k=s.sector_classify_top_k,
    )
    log.info(
        "SectorClassifierV2 ready — threshold=%.2f fetch_k=%d db=%s",
        s.sector_classify_threshold,
        s.sector_classify_top_k,
        "ok" if app.state.db_pool else "unavailable",
    )

    # RAG service
    app.state.rag = RAGService(
        st_model=model,
        llm_service=app.state.llm,
        db_pool=app.state.db_pool,
    )

    # JSON-backed in-memory sector classifier (tensor path, no DB per request)
    # threshold=0.635 is the calibrated value from Phase 2C analysis
    # (91.2% accuracy, 0 false-negatives on 35 in-domain + 33 OOD samples)
    app.state.json_classifier = build_json_classifier(model=model, threshold=0.635)
    if app.state.json_classifier:
        log.info("JsonSectorClassifier ready.")
    else:
        log.warning("JsonSectorClassifier not available — sectors.json not found.")

    # Knowledge expander — persists new queries/sectors after Groq fallback
    from pathlib import Path
    _artifacts = Path(__file__).resolve().parent.parent.parent.parent / "ai-search-engine" / "artifacts"
    if not _artifacts.exists():
        _artifacts = Path("/ai-search-engine/artifacts")  # Docker path
    app.state.knowledge_expander = KnowledgeExpander(
        sectors_path=_artifacts / "sectors.json",
        queries_path=_artifacts / "queries.json",
    )
    log.info("KnowledgeExpander ready — artifacts=%s", _artifacts)

    log.info("Startup complete.")
    yield

    await http.aclose()
    await _mcp_client.stop()
    await close_pool()


app = FastAPI(
    title="AI Search Engine — Python Service",
    version="2.0.0",
    lifespan=lifespan,
)

# CORS — allow the frontend served from any localhost port
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── existing routes (unchanged) ──────────────────────────────────────
app.include_router(health.router)
app.include_router(query.router)
app.include_router(discovery.router)

# ── new routes ───────────────────────────────────────────────────────
app.include_router(search_route.router)
app.include_router(analytics_route.router)
app.include_router(snapshots_route.router)
