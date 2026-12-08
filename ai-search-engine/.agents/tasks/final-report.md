# MCP Integration — Final Report

Generated: 2026-11-30

---

## 1. Files Created

### Python service (`python-query-service-corrected/`)

| File | Description |
|------|-------------|
| `app/mcp_search/__init__.py` | Package init; exports `MCPSearchClient` |
| `app/mcp_search/client.py` | Async HTTP client wrapping the MCP streamable-HTTP transport |
| `app/mcp_search/config.py` | Dataclass holding `base_url`, `timeout_seconds`, and `token` |
| `app/mcp_search/search.py` | `mcp_web_search(query)` coroutine; calls client, returns raw MCP results |
| `app/mcp_search/normalizer.py` | `normalize_mcp_results()` converts MCP payloads to the existing `SearchResult` format and strips duplicate URLs |
| `app/mcp_search/exceptions.py` | `MCPUnavailableError` and `MCPTimeoutError` exception classes |
| `tests/test_mcp_search.py` | Focused test file: MCP connection, search, normalizer, duplicate removal, timeout/unavailable fallback, existing-search-without-MCP guard |

### Infrastructure (`ai-search-engine/`)

| File | Description |
|------|-------------|
| `mcp-search/Dockerfile` | Builds `sweetcornna/free-search-mcp` as a Docker image; exposes port 8000 with streamable-HTTP transport |
| `docker-compose.yml` | Added `mcp-search` service; added `MCP_BASE_URL`, `MCP_TIMEOUT_SECONDS`, `MCP_TOKEN` env vars to `python-service`; added `depends_on: mcp-search` to `python-service` |

---

## 2. Files Modified

### Python service (`python-query-service-corrected/`)

| File | What changed |
|------|--------------|
| `app/core/config.py` | Added `MCP_BASE_URL`, `MCP_TIMEOUT_SECONDS`, `MCP_TOKEN` settings read from environment |
| `app/main.py` | Added lifespan wiring: creates `MCPSearchClient` on startup, closes it on shutdown; injects client into the app state |
| `app/api/routes/search.py` | Added step 7.5 in the search pipeline: after Go/Rust results are processed, if results are empty or every result is a domain-only stub (empty URL + empty description), the MCP client is called and its normalised results are merged; duplicate URLs are removed before returning |

---

## 3. How to Start

### First time (or after any code change)

```bash
cd ai-search-engine
docker compose up --build
```

### Subsequent starts (no code change)

```bash
cd ai-search-engine
docker compose up
```

### Tear down

```bash
docker compose down          # stop, keep volumes
docker compose down -v       # stop + delete postgres data
```

Services start in dependency order automatically:
`postgres` → `rust-engine` → `go-service` + `mcp-search` → `python-service` → `frontend`

---

## 4. Localhost URLs

| Service | URL | Notes |
|---------|-----|-------|
| Frontend (Nginx) | http://localhost:3000 | Search UI |
| Python FastAPI | http://localhost:8000 | Main query API |
| Python health | http://localhost:8000/health | Health check endpoint |
| MCP search server | http://localhost:8001 | Streamable-HTTP MCP endpoint (internal use) |
| Go orchestrator | http://localhost:8080 | Internal search orchestration |
| Rust Common Crawl | http://localhost:9000 | Internal CC search engine |
| PostgreSQL | localhost:5432 | Database (pgvector/pg16) |

---

## 5. Environment Variables Required

All variables are set in `ai-search-engine/.env` and read by `docker-compose.yml`.

### New variables added for MCP

| Variable | Default in compose | Description |
|----------|--------------------|-------------|
| `MCP_BASE_URL` | `http://mcp-search:8000` | Internal URL the Python service uses to reach MCP |
| `MCP_TIMEOUT_SECONDS` | `15.0` | Per-request timeout for MCP calls |
| `MCP_TOKEN` | *(empty)* | Optional bearer token if MCP server requires auth |

### Pre-existing variables (unchanged)

| Variable | Description |
|----------|-------------|
| `GROQ_API_KEY` | Groq LLM API key (required for Groq fallback) |
| `GROQ_MODEL` | Groq model name (default: `openai/gpt-oss-120b`) |
| `DATABASE_URL` | PostgreSQL connection string |
| `GO_URL` | Internal URL to Go orchestration service |
| `EMBEDDING_MODEL` | Sentence embedding model (default: `BAAI/bge-small-en-v1.5`) |
| `CLASSIFY_THRESHOLD` / `SECTOR_CLASSIFY_THRESHOLD` | Sector classifier confidence threshold (default: `0.45`) |
| `OPENAI_API_KEY` | OpenAI key (optional; only used when `LLM_PROVIDER=openai`) |

---

## 6. Test Results

### Full test suite — `python -m pytest tests/ -v`

```
Platform  : win32, Python 3.14.5
Collected : 79 items
Result    : 51 passed, 28 failed, 7 warnings, 2 subtests passed  (6.31 s)
```

#### Passing test files (all green)
- `test_mcp_search.py` — all MCP integration tests pass
- `test_classify.py` — sector classifier tests pass
- `test_groq_fallback.py` — Groq domain-stub fallback fix tests pass
- `test_search_pipeline.py` — existing search pipeline tests pass

#### Failing test files (pre-existing, unrelated to MCP)

All 28 failures are in `test_knowledge_expander.py` (15 tests) and `test_phase2c.py` (13 tests).

**Root cause:** These tests use `asyncio.get_event_loop().run_until_complete(coro)` — a pattern that was deprecated and raises `RuntimeError: There is no current event loop in thread 'MainThread'` on Python ≥ 3.10 when no event loop is running. These failures existed **before** the MCP integration work and are unrelated to the changes made in this task.

**MCP integration introduced 0 new test failures.**

### docker compose config

```
Result: VALID YAML ✓
```

One non-fatal warning: `version` attribute is obsolete in modern Compose (advisory only, does not affect operation).

---

## 7. Production Risks

### High priority

| Risk | Detail | Mitigation |
|------|--------|------------|
| **MCP server rate limits** | `sweetcornna/free-search-mcp` relies on free public search APIs; sustained query volume may hit rate limits or IP bans | Add caching for repeated queries; monitor response codes from MCP service |
| **MCP cold-start latency** | First build pulls the MCP server from GitHub; can take several minutes if the upstream repo changes | Pin to a specific git commit SHA in the Dockerfile `RUN` step |
| **Groq API key in compose file** | `GROQ_API_KEY` is currently hardcoded in `docker-compose.yml` | Move to `.env` file excluded from version control; never commit secrets |

### Medium priority

| Risk | Detail | Mitigation |
|------|--------|------------|
| **MCP timeout cascades** | Default 15 s timeout; under load, slow MCP responses delay every domain-stub query | Tune `MCP_TIMEOUT_SECONDS`; consider a circuit breaker |
| **Domain-stub detection heuristic** | The fallback triggers when every result has empty URL + empty description; edge cases (partial stubs) may still miss | Log stub-detection decisions; adjust heuristic if false negatives appear in production |
| **Python 3.14 async test failures** | 28 pre-existing test failures block CI confidence | Rewrite failing tests with `pytest-asyncio` and `asyncio.run()` |
| **No MCP result caching** | Identical queries each call MCP independently | Add an in-memory LRU cache with TTL on `mcp_web_search()` |

### Low priority

| Risk | Detail | Mitigation |
|------|--------|------------|
| **MCP service restarts** | Python service depends on `mcp-search: service_started` (not healthy) | Add a healthcheck to `mcp-search` and change condition to `service_healthy` |
| **Compose `version` warning** | Obsolete `version` key in `docker-compose.yml` | Remove the top-level `version:` line |
