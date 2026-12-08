"""Pydantic schemas for the main search, analytics, and snapshots endpoints."""
from __future__ import annotations
from typing import Any
from datetime import datetime
from pydantic import BaseModel, Field
import uuid


# ── Search ────────────────────────────────────────────────────────────────────

class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=500)
    sector: str = Field(default="auto", pattern="^(technology|medical|both|auto)$")
    filters: dict[str, Any] = Field(default_factory=dict)


class ResultItem(BaseModel):
    result_id: str | None = None
    title: str | None = None
    url: str | None = None
    description: str | None = None
    domain: str | None = None
    sector: str | None = None
    category: str | None = None
    similarity_score: float = 0.0
    relevance_score: float = 0.0
    trust_score: float = 0.5
    verification_status: str = "candidate"
    source_type: str = "common_crawl"


class SearchSummary(BaseModel):
    query: str
    normalized_query: str
    intent: str
    top_sector: str
    sectors_searched: list[str]
    total_results: int
    processing_time_ms: int
    summary_text: str = ""
    # Phase 2C — fine-grained sector classification (optional, never breaks existing clients)
    sector_id: int | None = None
    sector_name: str | None = None
    sector_code: str | None = None
    sector_similarity: float | None = None
    is_known_sector: bool | None = None
    # JSON classifier — top-3 sector matches (tensor-based, in-memory)
    json_top3: list[dict] | None = None


class SearchResponse(BaseModel):
    search_id: str
    summary: SearchSummary
    results: list[ResultItem]


# ── Analytics ─────────────────────────────────────────────────────────────────

class AnalyticsResponse(BaseModel):
    total_searches: int
    technology_searches: int
    medical_searches: int
    both_searches: int
    avg_response_time_ms: float
    top_domains: list[dict[str, Any]]
    top_categories: list[dict[str, Any]]
    recent_queries: list[dict[str, Any]]


# ── Snapshots ─────────────────────────────────────────────────────────────────

class SnapshotItem(BaseModel):
    id: str
    snapshot_name: str
    query: str
    sector: str | None
    result_count: int
    created_at: datetime


class SnapshotDetail(SnapshotItem):
    snapshot_data: dict[str, Any]


class CreateSnapshotRequest(BaseModel):
    search_id: str
    snapshot_name: str = Field(min_length=1, max_length=255)
