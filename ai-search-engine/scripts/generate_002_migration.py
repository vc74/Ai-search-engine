"""
generate_002_migration.py
─────────────────────────
Reads artifacts/sector_queries_2000.json (the single source of truth) and
writes database/migrations/002_200_sectors_and_queries.sql.

No sector values are hand-typed.  Every INSERT row is derived directly from
the JSON.  Run this script whenever the migration SQL needs to be regenerated.

Usage (from ai-search-engine/ project root):
    python scripts/generate_002_migration.py
"""

import json
import textwrap
from pathlib import Path

ROOT        = Path(__file__).resolve().parent.parent   # ai-search-engine/
JSON_PATH   = ROOT / "artifacts" / "sector_queries_2000.json"
OUT_PATH    = ROOT / "database" / "migrations" / "002_200_sectors_and_queries.sql"


def sq(val: str) -> str:
    """Escape single quotes for SQL string literals."""
    return val.replace("'", "''")


def main() -> None:
    with open(JSON_PATH, encoding="utf-8") as fh:
        payload = json.load(fh)

    queries_data: list[dict] = payload["queries"]

    # ── Derive one canonical sector record per sector_id ──────────────────────
    sectors: dict[int, dict] = {}
    for q in queries_data:
        sid = q["sector_id"]
        if sid not in sectors:
            sectors[sid] = {
                "id":              sid,
                "code":            q["sector_code"],
                "name":            q["sector_name"],
                "parent_category": q["parent_category"],
            }

    assert len(sectors) == 200,           f"Expected 200 sectors, got {len(sectors)}"
    assert sorted(sectors) == list(range(1, 201)), "Sector IDs are not continuous 1-200"

    # ── Sector IDs 3-200 for the INSERT block (1 & 2 handled via UPDATE) ──────
    new_sectors = [sectors[i] for i in range(3, 201)]

    # ── Build value tuples ────────────────────────────────────────────────────
    value_lines = []
    for s in new_sectors:
        value_lines.append(
            f"    ({s['id']}, '{sq(s['name'])}', '{sq(s['code'])}', "
            f"'{sq(s['parent_category'])}', true)"
        )
    values_block = ",\n".join(value_lines)

    sql = textwrap.dedent(f"""\
    -- =============================================================
    -- Migration: 002_200_sectors_and_queries.sql
    -- Generated automatically from artifacts/sector_queries_2000.json
    -- DO NOT hand-edit — regenerate with scripts/generate_002_migration.py
    --
    -- What this migration does (all operations are idempotent):
    --   1. Adds parent_category column to sectors.
    --   2. Sets parent_category on the two existing sectors (1=TECH, 2=MED)
    --      without changing their id, sector_name, or sector_code.
    --   3. Inserts sectors 3-200 with explicit IDs; skips on conflict.
    --   4. Resets the sectors sequence to MAX(id).
    --   5. Creates sector_queries table with UNIQUE(sector_id, query_text).
    --   6. Creates an index on sector_queries(sector_id).
    --
    -- Safe to run multiple times on the same database.
    -- =============================================================

    BEGIN;

    -- ─────────────────────────────────────────────────────────────
    -- 1. Add parent_category (idempotent: no-op if already exists)
    -- ─────────────────────────────────────────────────────────────
    ALTER TABLE sectors
        ADD COLUMN IF NOT EXISTS parent_category VARCHAR(100);

    -- ─────────────────────────────────────────────────────────────
    -- 2. Set parent_category on existing sectors 1 (TECH) and 2 (MED)
    --    Preserves sector_name = 'Technology' / 'Medical' exactly.
    -- ─────────────────────────────────────────────────────────────
    UPDATE sectors
       SET parent_category = '{sq(sectors[1]["parent_category"])}'
     WHERE id = 1 AND sector_code = 'TECH';

    UPDATE sectors
       SET parent_category = '{sq(sectors[2]["parent_category"])}'
     WHERE id = 2 AND sector_code = 'MED';

    -- ─────────────────────────────────────────────────────────────
    -- 3. Insert sectors 3-200 (all 198 rows, generated from JSON)
    --    ON CONFLICT (id): skip — never overwrite existing rows.
    --    ON CONFLICT (sector_name): also skip.
    --    Both UNIQUE constraints are handled safely.
    -- ─────────────────────────────────────────────────────────────
    INSERT INTO sectors (id, sector_name, sector_code, parent_category, is_active)
    VALUES
    {values_block}
    ON CONFLICT DO NOTHING;

    -- ─────────────────────────────────────────────────────────────
    -- 4. Advance sequence past highest inserted ID
    -- ─────────────────────────────────────────────────────────────
    SELECT setval('sectors_id_seq', (SELECT MAX(id) FROM sectors));

    -- ─────────────────────────────────────────────────────────────
    -- 5. Create sector_queries table
    --    UNIQUE(sector_id, query_text) makes the table idempotent
    --    for the embedding seed script.
    -- ─────────────────────────────────────────────────────────────
    CREATE TABLE IF NOT EXISTS sector_queries (
        id          SERIAL      PRIMARY KEY,
        sector_id   INT         NOT NULL REFERENCES sectors(id) ON DELETE CASCADE,
        query_text  TEXT        NOT NULL,
        embedding   vector(384),
        created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
        CONSTRAINT uq_sector_queries UNIQUE (sector_id, query_text)
    );

    -- ─────────────────────────────────────────────────────────────
    -- 6. Index for fast per-sector lookups
    -- ─────────────────────────────────────────────────────────────
    CREATE INDEX IF NOT EXISTS idx_sector_queries_sector_id
        ON sector_queries (sector_id);

    COMMIT;
    """)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(sql, encoding="utf-8")
    print(f"Written: {OUT_PATH}")
    print(f"  Sectors in INSERT block : {len(new_sectors)} (IDs 3-200)")
    print(f"  Approximate file size   : {len(sql):,} bytes")


if __name__ == "__main__":
    main()
