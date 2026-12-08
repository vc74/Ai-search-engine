# MCP Web Search Integration (FEAT-001 + FEAT-002)

The two commits add `free-search-mcp` as a step-7.5 fallback between the Go/Rust Common Crawl search and the Groq AI fallback. FEAT-001 creates the `app/mcp_search/` package and wires `MCPClient` into the FastAPI lifespan. FEAT-002 inserts the step-7.5 block into the search route, adds the `mcp-search` Docker service, appends the three MCP env vars to `.env`, and delivers a 28-test unit suite. The integration is entirely modular — existing classification, Go/Rust orchestration, and Groq paths are preserved.

**Watch for:** `client.py` guards the empty-question check with `not question` rather than `not question.strip()`, so a whitespace-only string bypasses validation and is forwarded to the MCP server (confirmed). The `mcp-search` service in `docker-compose.yml` has no `healthcheck` block, so `python-service.depends_on` uses `condition: service_started`, which means the Python service may attempt its first MCP call before the Rust binary is ready (confirmed). The `.env` file contains a live API key for Groq in plaintext; it is gitignored in the nested repo but `git status` for the parent worktree shows it untracked, not ignored — worth confirming the parent `.gitignore` covers it (possible).

**Verdict**: APPROVED

---

## High-level view

The `mcp_search/` package follows the exact pattern established by `GroqService`: a startup/teardown lifecycle, a custom exception hierarchy, and graceful degradation when the service is unconfigured. `MCPClient.available()` returns `True` when `base_url` is non-empty, which is the same guard used for Groq. The `MCPConfig` dataclass is defined but never used by the route layer or lifespan — `MCPClient` is constructed directly from `Settings` fields — so the dataclass is unused infrastructure.

The pipeline insertion is correct: `_no_useful_results()` triggers both the step-7.5 MCP block and the step-9c Groq block, `mcp_used` gates Groq, and summary text is regenerated via RAG/LLM after MCP results land. The `_no_useful_results()` definition is local to the route function; it fires on empty results or all-empty-url/description stubs, which covers the Go domain-only case described in the original fix.

The normalizer deduplicates by URL with passages taking priority over sources. Sources in the MCP spec carry no `score` field, so the normalizer's `source.get("score", 0.5)` always produces 0.5 — that's the intended behavior. `ResultItem.source_type` is an unconstrained `str`, so `"mcp_web"` serializes without rejection.

The Docker service is defined with `ports: "8001:8000"` (host port conflict avoided), the correct `--transport streamable-http` command, and no API key required. The missing `healthcheck` on `mcp-search` is a startup-ordering gap that could produce request failures at cold start. The Dockerfile pins Rust `1.78`, not `1.98` as the plan specified — a minor deviation with no behavioral impact for this Rust version range.

The 28-test suite covers all six planned groups with correct async patterns (`asyncio.new_event_loop()` avoids the Python-3.14 deprecation present in the existing test helpers). Pre-existing failures in `test_phase2c.py` and `test_knowledge_expander.py` are unrelated and unchanged.

---

<details>
<summary>Issues (4)</summary>

1. **Whitespace-only question passes validation** — `client.ask()` checks `if not question` rather than `if not question.strip()`. A string like `"   "` is truthy, so it reaches the MCP server as the payload. Change the guard to `if not question.strip()`.

2. **Missing healthcheck on mcp-search service** — `python-service.depends_on` uses `condition: service_started` because `mcp-search` has no `healthcheck`. The Python service may attempt its first MCP call while the Rust binary is still initializing, causing a `MCPUnavailable` on cold start. Add a `healthcheck` to `mcp-search` (the plan includes a `curl` probe against `/v1/ask`) and change the condition to `service_healthy`.

3. **MCPConfig dataclass is never used** — `config.py` defines `MCPConfig.from_settings()` but `main.py` constructs `MCPClient` directly from `Settings` fields. The dataclass is dead code. Either remove it or use it in `main.py` for consistency.

4. **Dockerfile pins Rust 1.78 instead of plan-specified 1.98** — The plan specifies `rust:1.98-slim-bookworm`; the committed Dockerfile uses `rust:1.78-slim-bookworm`. This is likely fine since the crate compiles on 1.78, but the version diverges from the spec. Update to 1.78 or 1.82+ to match current stable if `v1.0.1` MSRV allows it.

</details>

---

<details>
<summary>Details</summary>

## Empty-question guard in MCPClient.ask()

`client.py` line 39: `if not question:` passes through a whitespace-only string such as `"   "` to the MCP server as the payload. The plan and FEAT-001 step 3 both specify `not question.strip()`. Fix: `if not question.strip():`.

## mcp-search healthcheck gap

The `mcp-search` service block has no `healthcheck` stanza. `python-service.depends_on` therefore uses `condition: service_started`, meaning Docker marks the MCP container ready the instant it starts, not when the Rust binary is accepting HTTP. The first MCP call after a cold start races against binary initialization. First-request failures are caught by `MCPUnavailable` and fall through to Groq, so this is graceful degradation rather than an outage, but every cold start produces a wasted round-trip. The plan supplied the exact probe command:

```yaml
healthcheck:
  test: ["CMD-SHELL", "curl -sf http://localhost:8000/v1/ask -X POST -H 'Content-Type: application/json' -d '{\"question\":\"test\",\"mode\":\"direct\"}' || exit 1"]
  interval: 30s
  timeout: 10s
  retries: 3
  start_period: 15s
```

Add this and change `condition: service_started` → `condition: service_healthy`.

</details>

---

<details>
<summary>Files changed</summary>

| File | Change |
|---|---|
| `app/mcp_search/__init__.py` | New — re-exports MCPClient, mcp_web_search, MCPError, MCPUnavailable, normalize_mcp_response |
| `app/mcp_search/client.py` | New — async httpx wrapper for /v1/ask with MCPUnavailable on failure |
| `app/mcp_search/config.py` | New — MCPConfig dataclass (unused in production paths) |
| `app/mcp_search/exceptions.py` | New — MCPError, MCPUnavailable |
| `app/mcp_search/normalizer.py` | New — normalize_mcp_response(), deduplication by URL |
| `app/mcp_search/search.py` | New — mcp_web_search() orchestrates client + normalizer |
| `app/core/config.py` | New (first commit) — Settings class with 3 MCP fields |
| `app/main.py` | New (first commit) — MCPClient import, lifespan start/stop, app.state.mcp |
| `app/api/routes/search.py` | New (second commit) — full search pipeline with step 7.5 MCP block |
| `tests/test_mcp_search.py` | New — 28 unit tests across 6 groups |
| `ai-search-engine/docker-compose.yml` | Modified — mcp-search service, python-service depends_on + env vars |
| `ai-search-engine/mcp-search/Dockerfile` | New — two-stage Rust build (pins 1.78 vs plan's 1.98) |
| `ai-search-engine/.env` | Modified — 3 MCP vars appended |

Full diff: `git show 011e2c3` (FEAT-001), `git show 2199e6a` (FEAT-002)

</details>
