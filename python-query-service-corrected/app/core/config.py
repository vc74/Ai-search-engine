from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Embedding / sector classification
    embedding_model: str = "BAAI/bge-small-en-v1.5"
    classify_threshold: float = 0.45
    sector_classify_threshold: float = 0.45
    sector_classify_top_k: int = 30

    # PostgreSQL
    database_url: str = "postgresql://postgres:postgres@localhost:5432/ai_search_engine"

    # MCP web search — the only search provider
    mcp_base_url: str = "http://mcp-search:8000"
    mcp_token: str = ""
    mcp_timeout_seconds: float = 15.0


@lru_cache
def get_settings() -> Settings:
    return Settings()
