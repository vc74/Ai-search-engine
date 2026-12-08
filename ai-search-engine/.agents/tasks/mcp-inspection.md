# MCP Repo Inspection Report

Fetched on: 2025-07-29  
Source: https://github.com/sweetcornna/free-search-mcp (tag v1.0.1)

---

## Fetch Status

| URL | Status |
|-----|--------|
| README.md | 200 OK |
| Dockerfile | 200 OK |
| package.json | **404 Not Found** — project is pure Rust, no Node.js package |
| /contents/ (GitHub API) | 200 OK |

---

## 1. What HTTP endpoint does the MCP server expose?

The server has **two transport modes**:

### Primary transport: stdio (default)
The default transport is MCP over **stdio** (standard input/output). The Docker image and docker-compose.yml both default to this mode. No HTTP port is opened.

### Secondary transport: Streamable HTTP (opt-in)
When started with `--transport streamable-http`, the server exposes:

- **MCP endpoint:** `POST /mcp` (and `GET /mcp`) — Streamable HTTP MCP protocol
- **Ask shortcut:** `POST /v1/ask` and `GET /v1/ask?q=...`

Both endpoints are behind the same DNS-rebinding guard and optional Bearer token auth.

---

## 2. What port does it listen on?

| Setting | Value |
|---------|-------|
| Default port | **8000** |
| Default bind host | `127.0.0.1` (loopback only) |
| Configurable via CLI | `--port <N>` and `--host <addr>` |
| Configurable via env | `SEARCH_MCP_HTTP_PORT` / `SEARCH_MCP_HTTP_HOST` |
| Docker example | `-p 8000:8000` with `--host 0.0.0.0` |

> **Important:** stdio mode (the default) opens NO port at all.

---

## 3. What does the JSON response look like?

Exact field names are sourced from `crates/core/src/types.rs` (Rust structs, serialized camelCase).

### `search` tool → `SearchResponse`

```json
{
  "query":      "string",
  "scope":      "string",
  "results":    [ /* Hit[] */ ],
  "lead":       "string | undefined",
  "engines":    ["string"],
  "cached":     false,
  "cacheAgeS":  123,
  "elapsedMs":  456,
  "notes":      ["string"],
  "cacheKey":   "string | undefined",
  "agent":      { /* SearchAgentSummary, optional */ },
  "agentLane":  { /* AgentLaneReport, optional */ }
}
```

### `Hit` object (one result item)

```json
{
  "title":      "string",           // always present
  "url":        "string",           // always present
  "snippet":    "string",           // default ""
  "date":       "string | undefined",
  "dateSource": "string | undefined",
  "source":     "string",           // engine/source ID
  "sources":    ["string"],         // array of source IDs
  "score":      0.0,                // RRF score
  "kind":       "web|news|academic|record|vertical",
  "extra":      { /* arbitrary JSON, optional */ }
}
```

### `ask` tool → `AskResponse`

```json
{
  "question":    "string",
  "mode":        "direct|fast|agent",
  "answer":      "string | undefined",
  "passages":    [ /* AskPassage[] */ ],
  "sources":     [ /* AskSource[] */ ],
  "retrievedAt": "string (ISO-8601)",
  "cacheAgeS":   123,
  "elapsedMs":   456,
  "partial":     false,
  "dateNote":    "string | undefined"
}
```

### `AskPassage` object

```json
{
  "text":       "string",
  "title":      "string",
  "url":        "string",
  "date":       "string | undefined",
  "source":     "string | undefined",
  "cacheAgeS":  123,
  "score":      0.0
}
```

### `AskSource` object

```json
{
  "title":      "string",
  "url":        "string",
  "date":       "string | undefined",
  "source":     "string | undefined",
  "cacheAgeS":  123
}
```

> **Note:** All field names are camelCase in JSON (Rust `#[serde(rename_all = "camelCase")]`). Optional fields are omitted entirely when absent (not `null`). The `exec` tool returns arbitrary JSON (whatever the sandboxed JS code returns).

---

## 4. Is there a published Docker image on Docker Hub?

**No.** There is NO pre-built image on Docker Hub (`sweetcornna/free-search-mcp:latest` does not exist).

The image **must be built from source** using the provided Dockerfile:
```bash
docker compose build          # builds image: free-search-mcp:1.0.1
docker compose run --rm search-mcp
```

The Dockerfile is a multi-stage Rust build (~25 MB distroless result):
- Builder: `rust:1.98-slim-bookworm`
- Final image: `gcr.io/distroless/cc-debian12:nonroot`

The binary is also available via `uvx free-search-mcp` (PyPI wheel containing the prebuilt Rust binary — this is the recommended install path and avoids building from source).

---

## 5. Does it require any API keys or paid services?

**No API key is required for any default functionality.**

- Default web pool: `duckduckgo`, `bing`, `yahoojp`, `seznam` — all keyless
- Reserve engines: `yahoo`, `youcom`, `mwmbl` — all keyless
- Academic sources: `arxiv`, `crossref`, `openaire`, `europepmc` — all keyless
- All 500+ default sources operate without credentials

**Optional paid/authenticated add-ons** (none required):
- `SEARCH_MCP_AGENT_BACKEND=api` — requires `SEARCH_MCP_AGENT_API_KEY` (e.g. OpenAI key) for AI-generated answers
- `codex` agent lane — requires signing in with a ChatGPT paid plan account
- `antigravity` agent lane — requires signing in (opt-in Google; read ToS warning)
- `brave_api`, `serper`, `serpbase`, `tavily` — optional paid engines (not in default pool)

---

## 6. What search engine does it use under the hood?

The default keyless web pool uses **multiple engines simultaneously** (not just one):

| Pool | Engines |
|------|---------|
| Default primary | `duckduckgo`, `bing`, `yahoojp`, `seznam` |
| Reserve (hedging) | `yahoo`, `youcom`, `mwmbl` |
| News/freshness | `googlenews` (auto-joined for `freshness=day|week`) |
| Chinese queries | `so360`, `quark`, `baidu` |
| Korean queries | `naver`, `daum` |

Results are merged using **Weighted Reciprocal Rank Fusion (RRF)**: `sum(w / (60.0 + rank))`. The search engine sources are scraped/queried without API keys (HTML scraping for DuckDuckGo and Bing, etc.).

---

## 7. Are there any rate limits mentioned?

Yes — rate limits are enforced **server-side** (per outbound source), not per client:

| Setting | Default |
|---------|---------|
| `SEARCH_MCP_RATE_LIMIT_PER_MINUTE` | `30` requests/min per source (GCRA algorithm) |
| `SEARCH_MCP_FETCH_RATE_LIMIT_PER_MINUTE` | `20` page fetches/min (shared) |
| `SEARCH_MCP_REQUEST_TIMEOUT` | `5.0` seconds per engine request |
| `SEARCH_MCP_SEARCH_DEADLINE_SECONDS` | `8` seconds hard search deadline |
| `SEARCH_MCP_FETCH_TIMEOUT` | `25.0` seconds per page fetch |
| `exec` concurrent runs | max 4 simultaneous |
| `exec` host calls per run | 100 (max 300) |

No documented rate limit on incoming client requests (the rate limits govern outbound engine traffic only).

---

## Key Finding for Integration

**Critical architecture note:** This server is a **stdio-based MCP server** (Model Context Protocol over stdin/stdout), NOT a traditional HTTP REST API. It is designed to be spawned as a subprocess by an MCP client (Claude Code, Codex, etc.) and communicate over stdio.

To use it from Python (FastAPI), one of these approaches is needed:
1. **HTTP transport mode** (`--transport streamable-http`): Run as HTTP server on port 8000, call `POST /v1/ask` or the MCP `/mcp` endpoint. Requires bearer token for security.
2. **Subprocess + MCP protocol**: Spawn the binary as a child process and communicate via MCP JSON-RPC over stdio (complex).
3. **uvx install**: `uvx free-search-mcp` downloads a prebuilt binary via PyPI — avoids building Rust from source.

**Recommended Docker run command for HTTP mode:**
```bash
docker run --rm -p 127.0.0.1:8000:8000 \
  -e SEARCH_MCP_HTTP_TOKEN="your-secret-token" \
  free-search-mcp:1.0.1 \
  --transport streamable-http --host 0.0.0.0 --port 8000
```

**Python call to `/v1/ask`:**
```python
import httpx
resp = httpx.post(
    "http://127.0.0.1:8000/v1/ask",
    json={"question": "How does a PID controller work?", "mode": "fast"},
    headers={"Authorization": "Bearer your-secret-token"},
    timeout=30,
)
data = resp.json()
# data["answer"] — string or None
# data["passages"] — list of {text, title, url, date, score, ...}
# data["sources"]  — list of {title, url, date, source, ...}
```

**Python call to `search` tool via `/v1/ask` is NOT available — `/v1/ask` only wraps `ask`, not `search`.** To call `search`, the full MCP `tools/call` JSON-RPC must be sent to `POST /mcp`. See MCP spec for the envelope format.
