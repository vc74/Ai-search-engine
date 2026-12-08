"""
seed_200_sectors_and_embeddings.py
────────────────────────────────────
Phase 2B embedding seed script.

Reads artifacts/sector_queries_2000.json and inserts all 2,000
representative queries with their 384-d BGE-small-en-v1.5 embeddings
into the sector_queries table.

Prerequisites:
  - Migration 002_200_sectors_and_queries.sql has been applied.
  - DATABASE_URL and EMBEDDING_MODEL env-vars are set (or .env is loaded).

Idempotency:
  ON CONFLICT (sector_id, query_text) DO UPDATE SET embedding = EXCLUDED.embedding
  — safe to run again; re-seeds embeddings if needed.

Connection cleanup:
  Uses try/finally so the connection is always closed, even on failure.
  The batch insert is wrapped in a single transaction; on error the entire
  batch rolls back atomically.

Usage (run INSIDE the ai_python container):
    docker exec -e PYTHONPATH=/app ai_python \
        python /app/scripts/seed_200_sectors_and_embeddings.py

Or from the host after copying the script:
    docker cp scripts/seed_200_sectors_and_embeddings.py ai_python:/app/scripts/
    docker exec -e PYTHONPATH=/app ai_python \
        python /app/scripts/seed_200_sectors_and_embeddings.py
"""

import asyncio
import json
import sys
from collections import Counter
from pathlib import Path

import asyncpg
import numpy as np
from pgvector.asyncpg import register_vector
from sentence_transformers import SentenceTransformer

# ── Locate JSON relative to this script (works both on host and in container) ──
SCRIPT_DIR = Path(__file__).resolve().parent
ROOT       = SCRIPT_DIR.parent                              # ai-search-engine/
JSON_PATH  = ROOT / "artifacts" / "sector_queries_2000.json"

EXPECTED_SECTORS       = 200
EXPECTED_QUERIES       = 2000
EXPECTED_PER_SECTOR    = 10
EMBEDDING_DIM          = 384
ENCODE_BATCH_SIZE      = 64


# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────

def load_and_validate_json() -> list[dict]:
    """Load JSON and run structural assertions before touching the DB."""
    if not JSON_PATH.exists():
        raise FileNotFoundError(f"JSON artifact not found: {JSON_PATH}")

    with open(JSON_PATH, encoding="utf-8") as fh:
        payload = json.load(fh)

    queries: list[dict] = payload["queries"]

    assert len(queries) == EXPECTED_QUERIES, (
        f"Expected {EXPECTED_QUERIES} queries, got {len(queries)}"
    )
    per_sector = Counter(q["sector_id"] for q in queries)
    assert len(per_sector) == EXPECTED_SECTORS, (
        f"Expected {EXPECTED_SECTORS} sectors, got {len(per_sector)}"
    )
    bad = {sid: c for sid, c in per_sector.items() if c != EXPECTED_PER_SECTOR}
    assert not bad, f"Sectors with wrong query count: {bad}"

    dupe_texts = {t: c for t, c in Counter(q["query"] for q in queries).items() if c > 1}
    assert not dupe_texts, f"Duplicate query texts found: {list(dupe_texts.keys())[:5]}"

    print(f"[validate] JSON OK — {len(queries)} queries across {len(per_sector)} sectors.")
    return queries


def encode_queries(queries: list[dict], model_name: str) -> np.ndarray:
    """Encode all query texts; return float32 array of shape (N, 384)."""
    print(f"[encode]   Loading model '{model_name}' (uses cached weights)...")
    model = SentenceTransformer(model_name)

    texts = [q["query"] for q in queries]
    print(f"[encode]   Encoding {len(texts)} queries in batches of {ENCODE_BATCH_SIZE}...")
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        batch_size=ENCODE_BATCH_SIZE,
        show_progress_bar=True,
        convert_to_numpy=True,
    )
    embeddings = embeddings.astype(np.float32)

    assert embeddings.shape == (len(texts), EMBEDDING_DIM), (
        f"Unexpected embedding shape: {embeddings.shape}"
    )
    norms = np.linalg.norm(embeddings, axis=1)
    assert np.allclose(norms, 1.0, atol=1e-4), (
        f"Embeddings are not unit-normalised (max |norm-1|={np.max(np.abs(norms-1)):.6f})"
    )
    print(f"[encode]   Done. Shape={embeddings.shape}, dtype={embeddings.dtype}.")
    return embeddings


async def verify_sectors_exist(conn: asyncpg.Connection) -> None:
    """Assert all 200 sector IDs are present in the DB before inserting queries."""
    rows = await conn.fetch("SELECT id FROM sectors ORDER BY id;")
    db_ids = [r["id"] for r in rows]
    assert len(db_ids) == EXPECTED_SECTORS, (
        f"sectors table has {len(db_ids)} rows, expected {EXPECTED_SECTORS}. "
        "Run migration 002 first."
    )
    assert db_ids == list(range(1, EXPECTED_SECTORS + 1)), (
        "Sector IDs are not continuous 1-200."
    )
    print(f"[db-check] sectors table OK — {len(db_ids)} rows, IDs 1-200.")


async def upsert_embeddings(
    conn: asyncpg.Connection,
    queries: list[dict],
    embeddings: np.ndarray,
) -> None:
    """
    Insert all 2,000 (sector_id, query_text, embedding) rows in one transaction.
    ON CONFLICT updates the embedding so the script is fully re-runnable.
    """
    upsert_sql = """
        INSERT INTO sector_queries (sector_id, query_text, embedding)
        VALUES ($1, $2, $3)
        ON CONFLICT (sector_id, query_text)
        DO UPDATE SET embedding = EXCLUDED.embedding;
    """
    records = [
        (queries[i]["sector_id"], queries[i]["query"], embeddings[i])
        for i in range(len(queries))
    ]

    print(f"[db-write] Upserting {len(records)} rows in a single transaction...")
    async with conn.transaction():
        await conn.executemany(upsert_sql, records)
    print(f"[db-write] Transaction committed.")


async def verify_results(conn: asyncpg.Connection) -> None:
    """Post-insert sanity checks."""
    total = await conn.fetchval(
        "SELECT count(*) FROM sector_queries WHERE embedding IS NOT NULL;"
    )
    per_sector_bad = await conn.fetchval(
        """
        SELECT count(*) FROM (
            SELECT sector_id FROM sector_queries
            GROUP BY sector_id HAVING count(*) <> 10
        ) sub;
        """
    )
    dims = await conn.fetchval(
        "SELECT vector_dims(embedding) FROM sector_queries LIMIT 1;"
    )
    print(f"[verify]   Total rows with embeddings : {total}")
    print(f"[verify]   Sectors with ≠10 queries   : {per_sector_bad}")
    print(f"[verify]   Embedding dimension         : {dims}")

    assert int(total)            == EXPECTED_QUERIES,    f"Expected {EXPECTED_QUERIES}, got {total}"
    assert int(per_sector_bad)   == 0,                   "Some sectors have wrong query count"
    assert int(dims)             == EMBEDDING_DIM,       f"Wrong embedding dim: {dims}"
    print("[verify]   All post-insert checks passed.")


# ─────────────────────────────────────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────────────────────────────────────

async def main() -> None:
    # Import settings from the existing project config
    sys.path.insert(0, str(ROOT.parent / "python-query-service-corrected"))
    from app.core.config import get_settings  # type: ignore

    settings   = get_settings()
    db_url     = settings.database_url
    model_name = settings.embedding_model

    print("=" * 60)
    print("Phase 2B — Embedding Seed Script")
    print(f"  DB  : {db_url.split('@')[-1]}")   # never log credentials
    print(f"  Model: {model_name}")
    print("=" * 60)

    # Step 1: validate JSON
    queries = load_and_validate_json()

    # Step 2: generate embeddings (CPU; no DB connection yet)
    embeddings = encode_queries(queries, model_name)

    # Step 3: connect and ingest
    conn: asyncpg.Connection | None = None
    try:
        print(f"[connect]  Connecting to PostgreSQL...")
        conn = await asyncpg.connect(db_url)
        await register_vector(conn)

        await verify_sectors_exist(conn)
        await upsert_embeddings(conn, queries, embeddings)
        await verify_results(conn)

        print("\n✅  Seed completed successfully.")

    except Exception as exc:
        print(f"\n❌  Seed FAILED: {exc}", file=sys.stderr)
        raise

    finally:
        if conn is not None and not conn.is_closed():
            await conn.close()
            print("[connect]  Connection closed.")


if __name__ == "__main__":
    asyncio.run(main())
