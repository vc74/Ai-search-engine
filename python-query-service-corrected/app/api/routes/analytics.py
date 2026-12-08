"""Analytics endpoint — all stats from live DB queries."""
from __future__ import annotations
import logging
from fastapi import APIRouter, HTTPException
from app.db.connection import get_pool
from app.schemas.search import AnalyticsResponse

log = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1/analytics", tags=["analytics"])


@router.get("", response_model=AnalyticsResponse)
async def analytics():
    try:
        pool = await get_pool()

        # Total searches
        total = await pool.fetchval("SELECT COUNT(*) FROM search_queries")

        # By sector — use UPPER() to match TECH/MED seed codes
        tech_id = await pool.fetchval(
            "SELECT id FROM sectors WHERE UPPER(sector_code) = 'TECH'"
        )
        med_id = await pool.fetchval(
            "SELECT id FROM sectors WHERE UPPER(sector_code) = 'MED'"
        )
        tech_count = await pool.fetchval(
            "SELECT COUNT(*) FROM search_queries WHERE detected_sector = $1", tech_id
        ) if tech_id else 0
        med_count = await pool.fetchval(
            "SELECT COUNT(*) FROM search_queries WHERE detected_sector = $1", med_id
        ) if med_id else 0
        both_count = int(total or 0) - int(tech_count or 0) - int(med_count or 0)

        # Avg response time
        avg_time = await pool.fetchval(
            "SELECT AVG(processing_time_ms) FROM search_queries "
            "WHERE processing_time_ms IS NOT NULL"
        ) or 0.0

        # Top domains (by result count)
        top_domain_rows = await pool.fetch(
            """
            SELECT dr.domain_name, COUNT(*) AS hit_count
            FROM   search_results sr
            JOIN   domain_registry dr ON sr.domain_id = dr.id
            GROUP  BY dr.domain_name
            ORDER  BY hit_count DESC
            LIMIT  10
            """
        )
        top_domains = [dict(r) for r in top_domain_rows]

        # Top categories
        top_cat_rows = await pool.fetch(
            """
            SELECT c.category_name, s.sector_name, COUNT(*) AS hit_count
            FROM   search_results sr
            JOIN   categories c ON sr.category_id = c.id
            JOIN   sectors s    ON c.sector_id = s.id
            GROUP  BY c.category_name, s.sector_name
            ORDER  BY hit_count DESC
            LIMIT  10
            """
        )
        top_categories = [dict(r) for r in top_cat_rows]

        # Recent queries
        recent_rows = await pool.fetch(
            """
            SELECT id::text, user_query, created_at, processing_time_ms
            FROM   search_queries
            ORDER  BY created_at DESC
            LIMIT  10
            """
        )
        recent_queries = [dict(r) for r in recent_rows]

        return AnalyticsResponse(
            total_searches=int(total or 0),
            technology_searches=int(tech_count or 0),
            medical_searches=int(med_count or 0),
            both_searches=max(0, both_count),
            avg_response_time_ms=float(avg_time),
            top_domains=top_domains,
            top_categories=top_categories,
            recent_queries=recent_queries,
        )
    except Exception as e:
        log.error("Analytics query failed: %s", e)
        raise HTTPException(status_code=500, detail=str(e))
