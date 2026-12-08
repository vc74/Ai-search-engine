-- =============================================================
-- AI Search Engine — Database Schema
-- Database: ai_search_engine
--
-- Run this file against the target database:
--   psql -U <user> -d ai_search_engine -f schema.sql
--
-- To create the database first (run as superuser):
--   CREATE DATABASE ai_search_engine;
-- =============================================================

CREATE EXTENSION IF NOT EXISTS "vector";
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- =============================================================
-- 1. sectors
-- =============================================================
CREATE TABLE IF NOT EXISTS sectors (
    id              SERIAL PRIMARY KEY,
    sector_name     VARCHAR(100) NOT NULL UNIQUE,
    sector_code     VARCHAR(20)  NOT NULL UNIQUE,
    description     TEXT,
    parent_category VARCHAR(100),
    is_active       BOOLEAN      NOT NULL DEFAULT true,
    created_at      TIMESTAMPTZ  NOT NULL DEFAULT now()
);

-- =============================================================
-- 2. categories
-- =============================================================
CREATE TABLE IF NOT EXISTS categories (
    id            SERIAL PRIMARY KEY,
    sector_id     INT         NOT NULL REFERENCES sectors(id) ON DELETE CASCADE,
    category_name VARCHAR(100) NOT NULL,
    description   TEXT,
    is_active     BOOLEAN      NOT NULL DEFAULT true,
    created_at    TIMESTAMPTZ  NOT NULL DEFAULT now()
);

-- =============================================================
-- 3. domain_registry
-- =============================================================
CREATE TABLE IF NOT EXISTS domain_registry (
    id                  SERIAL PRIMARY KEY,
    sector_id           INT          NOT NULL REFERENCES sectors(id),
    category_id         INT          REFERENCES categories(id),
    domain_name         VARCHAR(255) NOT NULL UNIQUE,
    domain_related_url  TEXT,
    domain_type         VARCHAR(50)  DEFAULT 'verified',
    verification_status VARCHAR(50)  DEFAULT 'verified',
    trust_score         FLOAT        NOT NULL DEFAULT 0.5,
    is_active           BOOLEAN      NOT NULL DEFAULT true,
    created_at          TIMESTAMPTZ  NOT NULL DEFAULT now(),
    updated_at          TIMESTAMPTZ  NOT NULL DEFAULT now()
);

-- =============================================================
-- 4. domain_urls
-- =============================================================
CREATE TABLE IF NOT EXISTS domain_urls (
    id              SERIAL PRIMARY KEY,
    domain_id       INT         NOT NULL REFERENCES domain_registry(id) ON DELETE CASCADE,
    each_tech_url   TEXT        NOT NULL,
    url_type        VARCHAR(50) DEFAULT 'page',
    crawl_status    VARCHAR(50) DEFAULT 'pending',
    last_crawled_at TIMESTAMPTZ,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- =============================================================
-- 5. crawl_indexes
-- =============================================================
CREATE TABLE IF NOT EXISTS crawl_indexes (
    id               SERIAL PRIMARY KEY,
    domain_id        INT         NOT NULL REFERENCES domain_registry(id) ON DELETE CASCADE,
    index_name       VARCHAR(100),
    index_url        TEXT,
    crawl_timestamp  TIMESTAMPTZ,
    parquet_file_path TEXT,
    crawl_status     VARCHAR(50) DEFAULT 'pending',
    created_at       TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- =============================================================
-- 6. search_queries
-- =============================================================
CREATE TABLE IF NOT EXISTS search_queries (
    id                UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    user_query        TEXT        NOT NULL,
    normalized_query  TEXT,
    detected_intent   VARCHAR(100),
    detected_sector   INT         REFERENCES sectors(id),
    detected_category INT         REFERENCES categories(id),
    created_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
    processing_time_ms INT
);

-- =============================================================
-- 7. search_results
-- =============================================================
CREATE TABLE IF NOT EXISTS search_results (
    id                  UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    search_query_id     UUID        NOT NULL REFERENCES search_queries(id) ON DELETE CASCADE,
    domain_id           INT         REFERENCES domain_registry(id),
    result_title        TEXT,
    result_url          TEXT        NOT NULL,
    result_description  TEXT,
    sector_id           INT         REFERENCES sectors(id),
    category_id         INT         REFERENCES categories(id),
    similarity_score    FLOAT       DEFAULT 0.0,
    relevance_score     FLOAT       DEFAULT 0.0,
    verification_status VARCHAR(50) DEFAULT 'candidate',
    source_type         VARCHAR(50) DEFAULT 'web',
    embedding           vector(384),
    created_at          TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- =============================================================
-- 8. search_snapshots
-- =============================================================
CREATE TABLE IF NOT EXISTS search_snapshots (
    id              UUID        PRIMARY KEY DEFAULT gen_random_uuid(),
    search_query_id UUID        NOT NULL REFERENCES search_queries(id) ON DELETE CASCADE,
    snapshot_name   VARCHAR(255),
    result_count    INT         DEFAULT 0,
    snapshot_data   JSONB       NOT NULL DEFAULT '{}',
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- =============================================================
-- 9. sector_queries  (Phase 2B: representative queries + embeddings)
-- =============================================================
CREATE TABLE IF NOT EXISTS sector_queries (
    id          SERIAL      PRIMARY KEY,
    sector_id   INT         NOT NULL REFERENCES sectors(id) ON DELETE CASCADE,
    query_text  TEXT        NOT NULL,
    embedding   vector(384),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    CONSTRAINT uq_sector_queries UNIQUE (sector_id, query_text)
);

-- =============================================================
-- Indexes
-- =============================================================
CREATE INDEX IF NOT EXISTS idx_domain_registry_sector
    ON domain_registry(sector_id);

CREATE INDEX IF NOT EXISTS idx_domain_registry_category
    ON domain_registry(category_id);

CREATE INDEX IF NOT EXISTS idx_domain_registry_name
    ON domain_registry(domain_name);

CREATE INDEX IF NOT EXISTS idx_search_results_query
    ON search_results(search_query_id);

CREATE INDEX IF NOT EXISTS idx_search_results_sector
    ON search_results(sector_id);

CREATE INDEX IF NOT EXISTS idx_search_queries_created
    ON search_queries(created_at);

-- Index for fast per-sector lookups in sector_queries
CREATE INDEX IF NOT EXISTS idx_sector_queries_sector_id
    ON sector_queries (sector_id);

-- pgvector IVFFlat index for similarity search
CREATE INDEX IF NOT EXISTS idx_search_results_embedding
    ON search_results USING ivfflat (embedding vector_cosine_ops)
    WITH (lists = 100);
