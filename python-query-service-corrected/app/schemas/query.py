from typing import Any
from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    query: str = Field(min_length=2, max_length=500)


class QueryAnalysis(BaseModel):
    original_query: str
    normalized_query: str
    keywords: list[str]
    topic: str
    sector: str
    confidence: float


class SearchResponse(BaseModel):
    analysis: QueryAnalysis
    results: Any  # Go/Rust payload passed through unchanged
