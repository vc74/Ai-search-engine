"""Lightweight TypedDicts matching DB row shapes returned by asyncpg."""
from typing import TypedDict, Any
from datetime import datetime
import uuid


class SectorRow(TypedDict):
    id: int
    sector_name: str
    sector_code: str
    description: str | None
    is_active: bool


class CategoryRow(TypedDict):
    id: int
    sector_id: int
    category_name: str
    description: str | None
    is_active: bool


class DomainRow(TypedDict):
    id: int
    sector_id: int
    category_id: int
    domain_name: str
    domain_related_url: str | None
    domain_type: str
    verification_status: str
    trust_score: float
    is_active: bool


class SearchQueryRow(TypedDict):
    id: uuid.UUID
    user_query: str
    normalized_query: str
    detected_intent: str | None
    detected_sector: int | None
    detected_category: int | None
    created_at: datetime
    processing_time_ms: int | None


class SearchResultRow(TypedDict):
    id: uuid.UUID
    search_query_id: uuid.UUID
    domain_id: int | None
    result_title: str | None
    result_url: str
    result_description: str | None
    sector_id: int | None
    category_id: int | None
    similarity_score: float
    relevance_score: float
    verification_status: str
    source_type: str
    created_at: datetime


class SnapshotRow(TypedDict):
    id: uuid.UUID
    search_query_id: uuid.UUID
    snapshot_name: str
    result_count: int
    snapshot_data: Any
    created_at: datetime
