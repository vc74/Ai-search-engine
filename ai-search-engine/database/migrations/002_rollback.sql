-- =============================================================
-- Migration rollback: 002_rollback.sql
-- Undoes: 002_200_sectors_and_queries.sql
--
-- SAFETY GUARANTEE:
--   This script refuses to delete any sector that has live
--   references in categories, domain_registry, search_queries,
--   or search_results.  If any such reference exists the entire
--   transaction is aborted with a descriptive error.
--   Historical records are NEVER nullified or reassigned.
--
-- Expected state before running:
--   - Migration 002 was applied successfully.
--   - Seed script may or may not have run.
--   - All live FK references to sectors >= 3 must be absent.
--
-- Usage:
--   docker exec ai_postgres psql \
--       -U postgres -d ai_search_engine \
--       -f /path/to/002_rollback.sql
-- =============================================================

BEGIN;

-- ─────────────────────────────────────────────────────────────
-- SAFETY CHECK 1: categories
--   The categories table has ON DELETE CASCADE from sectors, so
--   if any category references a sector >= 3 it would be silently
--   removed by the DELETE below — which we must prevent.
-- ─────────────────────────────────────────────────────────────
DO $$
DECLARE v_count INT;
BEGIN
    SELECT count(*) INTO v_count
    FROM   categories
    WHERE  sector_id >= 3;

    IF v_count > 0 THEN
        RAISE EXCEPTION
            'ROLLBACK ABORTED: % row(s) in categories reference sector_id >= 3. '
            'Remove or reassign them manually before rolling back.',
            v_count;
    END IF;
END;
$$;

-- ─────────────────────────────────────────────────────────────
-- SAFETY CHECK 2: domain_registry
-- ─────────────────────────────────────────────────────────────
DO $$
DECLARE v_count INT;
BEGIN
    SELECT count(*) INTO v_count
    FROM   domain_registry
    WHERE  sector_id >= 3;

    IF v_count > 0 THEN
        RAISE EXCEPTION
            'ROLLBACK ABORTED: % row(s) in domain_registry reference sector_id >= 3. '
            'Remove or reassign them manually before rolling back.',
            v_count;
    END IF;
END;
$$;

-- ─────────────────────────────────────────────────────────────
-- SAFETY CHECK 3: search_queries
-- ─────────────────────────────────────────────────────────────
DO $$
DECLARE v_count INT;
BEGIN
    SELECT count(*) INTO v_count
    FROM   search_queries
    WHERE  detected_sector >= 3;

    IF v_count > 0 THEN
        RAISE EXCEPTION
            'ROLLBACK ABORTED: % row(s) in search_queries reference detected_sector >= 3. '
            'Historical records must not be modified.',
            v_count;
    END IF;
END;
$$;

-- ─────────────────────────────────────────────────────────────
-- SAFETY CHECK 4: search_results
-- ─────────────────────────────────────────────────────────────
DO $$
DECLARE v_count INT;
BEGIN
    SELECT count(*) INTO v_count
    FROM   search_results
    WHERE  sector_id >= 3;

    IF v_count > 0 THEN
        RAISE EXCEPTION
            'ROLLBACK ABORTED: % row(s) in search_results reference sector_id >= 3. '
            'Historical records must not be modified.',
            v_count;
    END IF;
END;
$$;

-- ─────────────────────────────────────────────────────────────
-- Step 1: Drop sector_queries (seed data only — no other FKs)
-- ─────────────────────────────────────────────────────────────
DROP TABLE IF EXISTS sector_queries;

-- ─────────────────────────────────────────────────────────────
-- Step 2: Delete only the sectors added by migration 002 (3-200)
--   Safe: all FK checks above passed and sector_queries is gone.
-- ─────────────────────────────────────────────────────────────
DELETE FROM sectors WHERE id >= 3;

-- ─────────────────────────────────────────────────────────────
-- Step 3: Reset sequence to current max (should be 2)
-- ─────────────────────────────────────────────────────────────
SELECT setval('sectors_id_seq', (SELECT COALESCE(MAX(id), 1) FROM sectors));

-- ─────────────────────────────────────────────────────────────
-- Step 4: Clear parent_category on sectors 1 and 2
--   (restores the column to its pre-migration NULL state)
-- ─────────────────────────────────────────────────────────────
UPDATE sectors SET parent_category = NULL WHERE id IN (1, 2);

-- ─────────────────────────────────────────────────────────────
-- Step 5: Drop the parent_category column
-- ─────────────────────────────────────────────────────────────
ALTER TABLE sectors DROP COLUMN IF EXISTS parent_category;

COMMIT;

-- Verification queries (run separately to confirm):
-- SELECT count(*) FROM sectors;               -- must be 2
-- SELECT id, sector_code FROM sectors;        -- must show TECH, MED
-- SELECT to_regclass('public.sector_queries');-- must be NULL
