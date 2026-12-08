"""Snapshots endpoints — save and retrieve full search result sets."""
from __future__ import annotations
import json
import logging
import uuid
from fastapi import APIRouter, HTTPException
from app.db.connection import get_pool
from app.schemas.search import SnapshotItem, SnapshotDetail, CreateSnapshotRequest

log = logging.getLogger(__name__)
router = APIRouter(prefix="/api/v1/snapshots", tags=["snapshots"])


@router.get("", response_model=list[SnapshotItem])
async def list_snapshots(limit: int = 50):
    try:
        pool = await get_pool()
        rows = await pool.fetch(
            """
            SELECT ss.id::text, ss.snapshot_name, ss.result_count, ss.created_at,
                   sq.user_query, sq.detected_sector,
                   sec.sector_name
            FROM   search_snapshots ss
            JOIN   search_queries   sq  ON ss.search_query_id = sq.id
            LEFT JOIN sectors       sec ON sq.detected_sector  = sec.id
            ORDER  BY ss.created_at DESC
            LIMIT  $1
            """,
            limit,
        )
        return [
            SnapshotItem(
                id=r["id"],
                snapshot_name=r["snapshot_name"],
                query=r["user_query"],
                sector=r["sector_name"],
                result_count=r["result_count"],
                created_at=r["created_at"],
            )
            for r in rows
        ]
    except Exception as e:
        log.error("List snapshots failed: %s", e)
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{snapshot_id}", response_model=SnapshotDetail)
async def get_snapshot(snapshot_id: str):
    try:
        pool = await get_pool()
        row = await pool.fetchrow(
            """
            SELECT ss.id::text, ss.snapshot_name, ss.result_count,
                   ss.snapshot_data, ss.created_at,
                   sq.user_query, sec.sector_name
            FROM   search_snapshots ss
            JOIN   search_queries   sq  ON ss.search_query_id = sq.id
            LEFT JOIN sectors       sec ON sq.detected_sector  = sec.id
            WHERE  ss.id = $1
            """,
            uuid.UUID(snapshot_id),
        )
        if not row:
            raise HTTPException(status_code=404, detail="Snapshot not found")
        data = row["snapshot_data"]
        if isinstance(data, str):
            data = json.loads(data)
        return SnapshotDetail(
            id=row["id"],
            snapshot_name=row["snapshot_name"],
            query=row["user_query"],
            sector=row["sector_name"],
            result_count=row["result_count"],
            created_at=row["created_at"],
            snapshot_data=data,
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("", response_model=SnapshotItem, status_code=201)
async def create_snapshot(body: CreateSnapshotRequest):
    try:
        pool = await get_pool()
        # Fetch the search results for this query
        results = await pool.fetch(
            """
            SELECT result_title, result_url, result_description,
                   similarity_score, relevance_score, verification_status, source_type
            FROM   search_results
            WHERE  search_query_id = $1
            ORDER  BY relevance_score DESC
            """,
            uuid.UUID(body.search_id),
        )
        query_row = await pool.fetchrow(
            "SELECT id, user_query, detected_sector FROM search_queries WHERE id = $1",
            uuid.UUID(body.search_id),
        )
        if not query_row:
            raise HTTPException(status_code=404, detail="Search not found")

        snapshot_data = {
            "search_id": body.search_id,
            "results": [dict(r) for r in results],
        }
        snap_id = uuid.uuid4()
        await pool.execute(
            """
            INSERT INTO search_snapshots
              (id, search_query_id, snapshot_name, result_count, snapshot_data)
            VALUES ($1, $2, $3, $4, $5)
            """,
            snap_id,
            uuid.UUID(body.search_id),
            body.snapshot_name,
            len(results),
            json.dumps(snapshot_data),
        )
        sector_row = await pool.fetchrow(
            "SELECT sector_name FROM sectors WHERE id = $1",
            query_row["detected_sector"],
        ) if query_row["detected_sector"] else None

        from datetime import datetime, timezone
        return SnapshotItem(
            id=str(snap_id),
            snapshot_name=body.snapshot_name,
            query=query_row["user_query"],
            sector=sector_row["sector_name"] if sector_row else None,
            result_count=len(results),
            created_at=datetime.now(timezone.utc),
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
