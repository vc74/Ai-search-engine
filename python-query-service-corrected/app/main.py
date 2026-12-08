import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import discovery, health, query
from app.api.routes import search as search_route
from app.api.routes import analytics as analytics_route
from app.api.routes import snapshots as snapshots_route
from app.core.config import get_settings
from app.core.logging import setup_logging
from app.db.connection import close_pool, get_pool
from app.mcp_search import MCPClient
from app.services.json_sector_classifier import build_json_classifier
from app.services.knowledge_expander import KnowledgeExpander
from app.services.sector_classifier_v2 import SectorClassifierV2

log = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    s = get_settings()

    # Embedding model — used by sector classifiers only (not for search)
    log.info("Loading embedding model %s ...", s.embedding_model)
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(s.embedding_model)

    # MCP web search client — the only search provider
    _mcp_client = MCPClient(
        base_url=s.mcp_base_url,
        token=s.mcp_token,
        timeout=s.mcp_timeout_seconds,
    )
    await _mcp_client.start()
    app.state.mcp = _mcp_client
    log.info("MCPClient ready — base_url=%s", s.mcp_base_url)

    # DB pool
    try:
        pool = await get_pool()
        app.state.db_pool = pool
        log.info("PostgreSQL pool ready.")
    except Exception as e:
        log.warning("PostgreSQL unavailable at startup: %s — continuing without DB", e)
        app.state.db_pool = None

    # 200-sector pgvector classifier
    app.state.sector_classifier = SectorClassifierV2(
        model=model,
        pool=app.state.db_pool,
        threshold=s.sector_classify_threshold,
        fetch_k=s.sector_classify_top_k,
    )
    log.info("SectorClassifierV2 ready — threshold=%.2f db=%s",
             s.sector_classify_threshold, "ok" if app.state.db_pool else "unavailable")

    # JSON in-memory sector classifier (calibrated threshold 0.635)
    app.state.json_classifier = build_json_classifier(model=model, threshold=0.635)
    if app.state.json_classifier:
        log.info("JsonSectorClassifier ready.")
    else:
        log.warning("JsonSectorClassifier not available — sectors.json not found.")

    # Knowledge expander — appends queries to queries.json after each search
    _artifacts = Path(__file__).resolve().parent.parent.parent.parent / "ai-search-engine" / "artifacts"
    if not _artifacts.exists():
        _artifacts = Path("/ai-search-engine/artifacts")
    app.state.knowledge_expander = KnowledgeExpander(
        sectors_path=_artifacts / "sectors.json",
        queries_path=_artifacts / "queries.json",
    )
    log.info("KnowledgeExpander ready — artifacts=%s", _artifacts)

    log.info("Startup complete.")
    yield

    await _mcp_client.stop()
    await close_pool()


app = FastAPI(
    title="AI Search Engine — Python Service",
    version="3.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(query.router)
app.include_router(discovery.router)
app.include_router(search_route.router)
app.include_router(analytics_route.router)
app.include_router(snapshots_route.router)
