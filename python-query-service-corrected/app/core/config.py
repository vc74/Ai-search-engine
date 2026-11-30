from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Go orchestrator
    go_url: str = "http://localhost:8080"
    go_search_path: str = "/api/v1/search"        # legacy discovery route
    go_internal_query_path: str = "/internal/query"
    go_timeout_seconds: float = 120.0

    # Embedding / classification
    embedding_model: str = "BAAI/bge-small-en-v1.5"
    classify_threshold: float = 0.45

    # Discovery cache + Parquet
    cache_ttl_seconds: int = 1800
    parquet_max_files: int = 3
    parquet_max_row_groups_per_file: int = 2
    cc_crawl_id: str = "CC-MAIN-2025-18"
    candidate_limit: int = 10

    # PostgreSQL
    database_url: str = "postgresql://postgres:postgres@localhost:5432/ai_search_engine"

    # LLM (optional — no crash if key missing)
    llm_provider: str = "auto"       # auto | openai | local
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"

    # Groq fallback (Phase 2C — out-of-scope queries)
    groq_api_key: str = ""
    groq_model: str = "llama-3.3-70b-versatile"
    groq_base_url: str = "https://api.groq.com/openai/v1"
    groq_timeout_seconds: float = 20.0

    # 200-sector embedding classifier (Phase 2C)
    sector_classify_threshold: float = 0.45
    sector_classify_top_k: int = 30

    # MCP web search fallback
    mcp_base_url: str = "http://mcp-search:8000"
    mcp_token: str = ""
    mcp_timeout_seconds: float = 15.0


@lru_cache
def get_settings() -> Settings:
    return Settings()
