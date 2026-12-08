# AI-Powered Technology & Medical Search Engine — Full Implementation Review

The implementation assembles a five-service AI search engine: a Python FastAPI backend for query processing and LLM classification, a Go orchestrator for fan-out coordination, a Rust domain discovery engine, PostgreSQL for state and analytics, and an HTML/JS frontend. The architecture matches the specified design, all three original Python routes remain intact, and the graceful-degradation requirements are largely met. However, several blocking bugs prevent the system from working correctly in a Docker Compose deployment, and a committed `.env` file leaks default credentials.

**Watch for:**
- **confirmed** — Go never connects to Postgres in Docker because `docker-compose.yml` passes `DATABASE_URL` but `config.go` reads `DB_URL`. All DB-sourced results are silently dropped.
- **confirmed** — Python sends `"query"` to Go's `/internal/query`, but Go's `QueryRequest` struct expects `"original_query"`. Go receives an empty `OriginalQuery` on every request.
- **confirmed** — Analytics and sector FK writes both query `sector_code = 'tech'` / `'medical'` (lowercase), but seed data inserts `'TECH'` / `'MED'`. Technology and medical search counts are permanently 0; all searches are counted as "both". The sector FK on `search_queries` and `search_results` is never set.
- **confirmed** — `.env` is committed to the repository with default credentials.

**Verdict**: NEEDS_CHANGES

---

## High-level view

The Go service silently loses its PostgreSQL connection on every Docker Compose startup because the compose file injects `DATABASE_URL` while `config.go` reads `DB_URL`. The fallback is `store = nil`, which means the DB domain fan-out goroutine never runs. Combined with Rust's keyword filter short-circuit (all domains are returned regardless of query keywords), Go will only return Rust candidates with no DB or Common Crawl enrichment.

The Python-to-Go API contract has a field name mismatch. Python posts `"query"` and `"query_id"` to `/internal/query`; Go's `QueryRequest` struct expects `"original_query"` and has no `query_id` field. Go decodes a struct with an empty `OriginalQuery` on every search. Because logging uses `NormalizedQuery` (correctly mapped), the mismatch is invisible in logs, making it easy to miss.

The sector code case mismatch is a data integrity bug that affects every analytics metric and every FK relationship. The DB has `'TECH'` and `'MED'`; analytics queries and search persistence both use lowercase. All per-sector counts in the analytics dashboard will be 0, and the `detected_sector` FK on `search_queries` will always be NULL.

The RAG service constructs a pgvector query by passing `str(embedding)` — a Python list formatted as `[0.1, 0.2, ...]` — as `$1::vector`. asyncpg does not serialize Python lists to the pgvector wire format this way; this will raise a `DataError` at runtime. The exception is caught and returns empty retrieval, so RAG silently fails rather than crashing, but the feature is effectively disabled.

The frontend hardcodes `http://localhost:8000` as the API base URL. This works for local development but breaks in any Docker or remote deployment where the Python service is not on the user's localhost. The URL needs to be configurable, or the nginx reverse proxy needs to route `/api/*` to the Python service so the frontend can use a relative path.

The committed `.env` file establishes a pattern that makes it easy to accidentally commit production credentials later; it should be gitignored.

---

<details>
<summary>Issues (8)</summary>

1. **Go DB env var mismatch** — `docker-compose.yml` sets `DATABASE_URL` for the go-service container, but `config/config.go` reads `DB_URL`. In Docker, Go always falls back to the localhost default, store is nil, and all DB domain results are dropped. Rename the compose env var to `DB_URL`, or change `config.go` to read `DATABASE_URL`.

2. **Python→Go field name mismatch** — Python posts `"query"` and `"query_id"` but Go's `QueryRequest` decodes `"original_query"` and `"normalized_query"`. `OriginalQuery` is always empty; `query_id` is silently dropped. Update the Python `go_payload` dict to use `"original_query"` as the key (renaming from `"query"`), or update the Go struct to match.

3. **Sector code case mismatch** — `analytics.py` queries `sector_code = 'tech'` / `'medical'`; `search.py` queries `sector_code = 'tech'` / `'medical'`; seed inserts `'TECH'` / `'MED'`. All sector FK lookups return NULL. Fix the Python queries to use `'TECH'` and `'MED'`, or change the seed to lowercase.

4. **RAG vector serialization failure** — `rag_service.py` calls `str(embedding)` to pass a Python float list as `$1::vector`. asyncpg cannot bind a string representation of a list to a `vector` column. Use the `pgvector` Python client's `register_vector` or pass a typed numpy array. Currently all RAG retrievals silently return empty.

5. **Committed `.env` with credentials** — `.env` is present in the repository with `POSTGRES_PASSWORD=postgres`. Add `.env` to `.gitignore` and document that operators must copy `.env.example` to `.env`.

6. **Frontend hardcoded API base URL** — `api.js` hardcodes `const BASE_URL = 'http://localhost:8000'`. In Docker Compose, the frontend is served by nginx on port 3000, and the Python service is not reachable at localhost from the user's browser if running on a remote host. Either make the base URL configurable via a build-time variable or proxy `/api/` through the nginx config.

7. **Rust keyword filter no-op** — `parquet_reader.rs` filters domains by keyword match but always appends `|| true`, meaning every domain in the static list is returned for every query regardless of keywords. This isn't a crash, but it means Rust results are never query-specific. Remove `|| true` to restore keyword filtering.

8. **Go DB URL scheme mismatch** — The Go compose env sets `DATABASE_URL` with scheme `postgres://` (without `ql`), while pgx accepts both. This is not a blocking issue if the env var name is fixed (#1), but worth noting in case the driver is finicky on some pgx versions.

</details>

---

<details>
<summary>Details</summary>

## Go DB connection failure in Docker

`config.go` reads the database URL with `getEnv("DB_URL", ...)`. The docker-compose service block sets the environment variable as `DATABASE_URL`. When the container starts, `DB_URL` is unset, so Go uses its hardcoded default `postgresql://postgres:postgres@localhost:5432/ai_search_engine`. The `localhost` hostname does not resolve to the Postgres container, so `db.InitPool` fails, the warning `"postgres unavailable; DB features disabled"` is logged, and `store` is set to nil. The DB domain fan-out branch in the orchestrator is guarded by `if o.db != nil`, so it is skipped entirely. The only results returned are from Rust's static domain list.

The fix is one line: change `DATABASE_URL` to `DB_URL` in the go-service environment block in `docker-compose.yml` (or change `config.go` to also check `DATABASE_URL`).

## Python→Go request contract break

Python's `search.py` builds the outbound payload as:

```python
go_payload = {
    "query_id":        str(uuid.uuid4()),
    "query":           body.query,          # ← Go expects "original_query"
    "normalized_query": normalized,
    "intent":          intent,
    "sector":          resolved_sector,
    "category":        analysis.topic,
    "filters":         body.filters,
}
```

Go's `QueryRequest` struct has `json:"original_query"` and `json:"normalized_query"`. Because `"query"` is not mapped to any field, `OriginalQuery` decodes as an empty string. The `Keywords` field is also never populated (Python sends no `"keywords"` key), so the Rust discovery request always sends `[]` as keywords, and all Rust domain scoring is based on sector alone rather than query keywords. The Go orchestrator still functions and returns results, but they are not query-specific.

## Sector code case mismatch

The seed inserts `sector_code = 'TECH'` and `sector_code = 'MED'`. Two separate code paths use the wrong case:

`analytics.py`:
```python
tech_id = await pool.fetchval("SELECT id FROM sectors WHERE sector_code = 'tech'")
med_id  = await pool.fetchval("SELECT id FROM sectors WHERE sector_code = 'medical'")
```

`search.py`:
```python
row = await pool.fetchrow(
    "SELECT id FROM sectors WHERE sector_code = $1",
    "tech" if resolved_sector == "technology" else "medical",
)
```

Both return `None`. In analytics, `both_searches = total - tech_count - med_count` becomes `total - 0 - 0 = total`, so every search is counted as "both" regardless of actual sector. In the search pipeline, `sector_id` is always `None`, so `detected_sector` on `search_queries` and `sector_id` on `search_results` are always NULL. Any downstream query joining on `detected_sector` (the snapshots join, the analytics per-sector drill-down) returns nothing useful.

## RAG vector serialization

`rag_service.py` encodes the embedding as `str(embedding)` and passes it directly as a query parameter:

```python
embedding = self._embed(query)   # returns list[float]
rows = await self._pool.fetch(
    "... WHERE embedding IS NOT NULL ORDER BY embedding <=> $1::vector ...",
    str(embedding),              # "[0.123, 0.456, ...]" — not a valid pgvector binding
    top_k,
)
```

asyncpg will attempt to bind a Python string to the `vector` type. pgvector's asyncpg codec must be registered via `pgvector.asyncpg.register_vector(conn)` for this to work. Without registration, asyncpg sends a plain string and the server rejects it with a type error. The `except Exception` block catches it silently and returns `[]`. The fix is to register the pgvector codec on pool creation in `connection.py` and pass the embedding as a numpy array or the pgvector `Vector` type.

## Rust keyword filter short-circuit

`parquet_reader.rs` intends to filter the static domain list by keyword match:

```rust
.filter(|(domain, _)| {
    if kws.is_empty() {
        return true;
    }
    kws.iter().any(|kw| domain.contains(kw.as_str()))
        || true  // ← always returns true
})
```

The `|| true` after the keyword check makes the predicate unconditionally `true`, so all 33 domains are always returned to Go regardless of the query. This means Rust contributes up to 33 results on every request with no relevance to the query. Removing `|| true` restores the intended keyword filtering.

## Committed `.env` with credentials

`ai-search-engine/.env` is present in the repository with `POSTGRES_PASSWORD=postgres`. Add `.env` to `.gitignore` and document that operators must copy from `.env.example`.

## Frontend hardcoded origin

`frontend/services/api.js` hardcodes `const BASE_URL = 'http://localhost:8000'`. The nginx config already proxies API calls to the Python service, but `api.js` bypasses that proxy and goes directly to port 8000. In any deployment where the browser is not on the same machine as the backend, this URL is unreachable. Change `BASE_URL` to `''` so fetch calls use the relative path and the nginx proxy handles routing.

## Test coverage gaps

No tests cover the new routes (`/api/v1/search`, `/api/v1/analytics`, `/api/v1/snapshots`), `LLMService`, `RAGService`, `OrchestratorClient`, or any Go or Rust code. The existing `tests/test_pure.py` covers only the pre-existing pipeline. The sector code case mismatch and the RAG serialization bug would both be caught by integration tests against a live DB.

## File map

</details>

---

<details>
<summary>File map</summary>

| File | What changed |
|---|---|
| `python-query-service-corrected/app/main.py` | Adds LLM, RAG, DB pool initialization; registers 3 new routers |
| `python-query-service-corrected/app/api/routes/search.py` | New `/api/v1/search` endpoint — full pipeline |
| `python-query-service-corrected/app/api/routes/analytics.py` | New `/api/v1/analytics` endpoint — live DB stats |
| `python-query-service-corrected/app/api/routes/snapshots.py` | New `/api/v1/snapshots` CRUD |
| `python-query-service-corrected/app/services/llm_service.py` | LLM abstraction with OpenAI + local fallback |
| `python-query-service-corrected/app/services/rag_service.py` | RAG retrieval via pgvector |
| `python-query-service-corrected/app/services/intent_classifier.py` | Intent classification with LLM + heuristic fallback |
| `python-query-service-corrected/app/services/sector_classifier.py` | Sector classification with embedding + keyword fallback |
| `python-query-service-corrected/app/services/query_normalizer.py` | Unicode + base normalizer pipeline |
| `python-query-service-corrected/app/services/result_processor.py` | Dedup + trust enrichment + sort |
| `python-query-service-corrected/app/services/relevance_scorer.py` | Weighted relevance score (similarity + trust) |
| `python-query-service-corrected/app/services/orchestrator_client.py` | Go HTTP client with legacy + v2 search paths |
| `python-query-service-corrected/app/schemas/search.py` | Pydantic schemas for search/analytics/snapshots |
| `python-query-service-corrected/app/core/config.py` | Settings extended with DB, LLM, Go path vars |
| `python-query-service-corrected/app/db/connection.py` | asyncpg pool singleton |
| `ai-search-engine/go-service/cmd/main.go` | Go server entry point; wires all handlers |
| `ai-search-engine/go-service/config/config.go` | Env-driven config (reads `DB_URL` — mismatch with compose) |
| `ai-search-engine/go-service/internal/orchestrator/orchestrator.go` | Concurrent DB + Rust + CC fan-out |
| `ai-search-engine/go-service/internal/commoncrawl/client.go` | CDXJ streaming client |
| `ai-search-engine/go-service/internal/db/postgres.go` | pgx domain query |
| `ai-search-engine/go-service/internal/rust/client.go` | HTTP client for Rust with graceful fallback |
| `ai-search-engine/go-service/internal/handler/query.go` | POST `/internal/query` handler |
| `ai-search-engine/rust-engine/src/main.rs` | Actix-web server |
| `ai-search-engine/rust-engine/src/parquet_reader.rs` | Static domain list (Parquet stub); keyword filter broken |
| `ai-search-engine/rust-engine/src/domain_discovery.rs` | Discovers + scores domain candidates |
| `ai-search-engine/rust-engine/src/sector_processor.rs` | Assigns categories and scores |
| `ai-search-engine/rust-engine/src/result_serializer.rs` | Serializes discovery response |
| `ai-search-engine/database/schema.sql` | Full schema (sectors, categories, domains, results, snapshots) |
| `ai-search-engine/database/migrations/001_initial.sql` | Same schema as migration |
| `ai-search-engine/database/seed.sql` | Seed for 2 sectors, 16 categories, 30 domains |
| `ai-search-engine/docker-compose.yml` | Five-service compose; Go `DATABASE_URL` env var is wrong |
| `ai-search-engine/.env` | **Committed credentials file — should be gitignored** |
| `ai-search-engine/.env.example` | Correctly documented env template |
| `ai-search-engine/frontend/index.html` | Full SPA — search, analytics, snapshots, settings pages |
| `ai-search-engine/frontend/services/api.js` | Fetch wrappers; BASE_URL hardcoded to localhost |

Full diff: compare `main` branch against current working tree in this repository.

</details>
