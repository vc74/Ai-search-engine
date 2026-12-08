# Implementation Plan — MCP Web Search Integration (Step 7.5)

> Source: sweetcornna/free-search-mcp v1.0.1  
> Transport used: **Streamable HTTP** (`--transport streamable-http`)  
> Python calls: `POST http://mcp-search:8000/v1/ask` (ask tool)  
> No Docker Hub image — image must be built from source (Dockerfile present in repo)  
> No API keys required for default web search pool  
> httpx is already in requirements.txt — no new dependencies needed

---

## Strict Constraints

- Do NOT modify `frontend/index.html`
- Do NOT modify database schemas
- Do NOT remove the Groq fallback — MCP is inserted BEFORE it, Groq remains final fallback
- Do NOT add dependencies beyond `httpx` (already present)
- Do NOT invent API endpoints — only `/v1/ask` (confirmed by inspection report)
- All new Python files are under `app/mcp_search/`

---

## Port conflict note

The existing Python service (`python-service` in docker-compose) already binds host port **8000**. The MCP service must therefore be mapped to a **different host port** (`8001`). Inside the Docker network, the container still listens on port 8000. The Python service calls it via the internal Docker hostname `http://mcp-search:8000/v1/ask`.

---

- [ ] 1. Create `app/mcp_search/exceptions.py`

      Define two exception classes used throughout the module.

      ```python
      class MCPError(Exception):
          """Base exception for all MCP client errors."""

      class MCPUnavailable(MCPError):
          """Raised when MCP service is unreachable, times out, or returns non-2xx."""
      ```

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\mcp_search\exceptions.py`

      Verify: `python -c "from app.mcp_search.exceptions import MCPError, MCPUnavailable; print('ok')"` from the python-query-service-corrected directory — prints `ok`.

---

- [ ] 2. Create `app/mcp_search/config.py`

      Thin dataclass that holds MCP-specific settings, populated from environment variables already loaded by pydantic-settings in `app/core/config.py`. This file does NOT define a new `BaseSettings` — it reads from the existing `Settings` object.

      ```python
      from dataclasses import dataclass

      @dataclass
      class MCPConfig:
          base_url: str         # e.g. "http://mcp-search:8000"
          token: str            # Bearer token for MCP HTTP auth
          timeout: float        # seconds for /v1/ask call

          @classmethod
          def from_settings(cls, s) -> "MCPConfig":
              return cls(
                  base_url=s.mcp_base_url,
                  token=s.mcp_token,
                  timeout=s.mcp_timeout_seconds,
              )
      ```

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\mcp_search\config.py`

      Verify: imports cleanly once Step 4 (config.py Settings additions) is done.

---

- [ ] 3. Create `app/mcp_search/client.py`

      Async HTTP client wrapper around `POST /v1/ask`. Uses the `httpx.AsyncClient` already pattern-established by `OrchestratorClient`. Raises `MCPUnavailable` on timeout, connection error, or non-2xx.

      ```python
      import httpx
      import logging
      from app.mcp_search.exceptions import MCPUnavailable

      log = logging.getLogger(__name__)

      class MCPClient:
          """Thin async wrapper around the free-search-mcp /v1/ask endpoint."""

          def __init__(self, base_url: str, token: str, timeout: float) -> None:
              self._base_url = base_url.rstrip("/")
              self._token    = token
              self._timeout  = timeout
              self._client: httpx.AsyncClient | None = None

          async def start(self) -> None:
              """Create the underlying httpx.AsyncClient. Call once at app startup."""
              self._client = httpx.AsyncClient(timeout=self._timeout)

          async def stop(self) -> None:
              """Close the underlying httpx.AsyncClient. Call at app shutdown."""
              if self._client:
                  await self._client.aclose()
                  self._client = None

          def available(self) -> bool:
              """Return True when base_url is configured (non-empty)."""
              return bool(self._base_url)

          async def ask(self, question: str, mode: str = "fast") -> dict:
              """
              Call POST /v1/ask and return the parsed JSON response dict.

              Args:
                  question: the search query string
                  mode: "direct" | "fast" | "agent"  (default "fast")

              Returns:
                  Parsed AskResponse dict with keys:
                    "answer"   – str | None
                    "passages" – list[dict] with keys: text, title, url, date, score
                    "sources"  – list[dict] with keys: title, url, date, source

              Raises:
                  MCPUnavailable: on timeout, connection error, or non-2xx response
                  ValueError: if question is empty
              """
              if not question.strip():
                  raise ValueError("question must not be empty")
              if self._client is None:
                  raise MCPUnavailable("MCPClient not started — call start() first")

              headers = {}
              if self._token:
                  headers["Authorization"] = f"Bearer {self._token}"

              try:
                  resp = await self._client.post(
                      f"{self._base_url}/v1/ask",
                      json={"question": question, "mode": mode},
                      headers=headers,
                  )
              except httpx.TimeoutException as exc:
                  raise MCPUnavailable(f"MCP /v1/ask timed out: {exc}") from exc
              except httpx.RequestError as exc:
                  raise MCPUnavailable(f"MCP connection error: {exc}") from exc

              if resp.status_code != 200:
                  raise MCPUnavailable(
                      f"MCP /v1/ask returned HTTP {resp.status_code}: {resp.text[:200]}"
                  )

              return resp.json()
      ```

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\mcp_search\client.py`

      Verify: `python -c "from app.mcp_search.client import MCPClient; print('ok')"` — prints `ok`.

---

- [ ] 4. Create `app/mcp_search/normalizer.py`

      Converts the MCP `AskResponse` dict (camelCase fields, as confirmed by inspection report) into the existing `ResultItem`-compatible dict format used throughout `search.py`. Deduplicates by URL.

      Field mapping (from inspection report `AskPassage` and `AskSource` objects):

      | MCP field       | ResultItem field      | Notes                            |
      |-----------------|-----------------------|----------------------------------|
      | `title`         | `title`               | from passage or source           |
      | `url`           | `url`                 | from passage or source           |
      | `text`          | `description`         | passage only; sources have none  |
      | `score`         | `similarity_score`    | passage only; default 0.5        |
      | —               | `source_type`         | always `"mcp_web"`               |
      | —               | `verification_status` | always `"candidate"`             |
      | —               | `trust_score`         | always `0.5`                     |
      | —               | `relevance_score`     | always `0.0` (rescored later)    |

      ```python
      from __future__ import annotations

      def normalize_mcp_response(ask_response: dict) -> list[dict]:
          """
          Convert an AskResponse dict from /v1/ask into a list of result dicts
          compatible with the existing ResultItem schema.

          Priority: passages first (they have text/snippet), then sources.
          Deduplicates by URL — first occurrence wins.

          Args:
              ask_response: parsed JSON from POST /v1/ask

          Returns:
              List of dicts with keys matching ResultItem fields.
              Empty list if ask_response has no passages and no sources.
          """
          seen_urls: set[str] = set()
          results: list[dict] = []

          # 1. Passages — preferred; carry snippet text
          for p in ask_response.get("passages") or []:
              url = (p.get("url") or "").strip()
              if not url or url in seen_urls:
                  continue
              seen_urls.add(url)
              results.append({
                  "title":               p.get("title") or "",
                  "url":                 url,
                  "description":         p.get("text") or "",
                  "similarity_score":    float(p.get("score") or 0.5),
                  "relevance_score":     0.0,
                  "trust_score":         0.5,
                  "verification_status": "candidate",
                  "source_type":         "mcp_web",
              })

          # 2. Sources — fallback for items not covered by passages
          for s in ask_response.get("sources") or []:
              url = (s.get("url") or "").strip()
              if not url or url in seen_urls:
                  continue
              seen_urls.add(url)
              results.append({
                  "title":               s.get("title") or "",
                  "url":                 url,
                  "description":         "",
                  "similarity_score":    0.5,
                  "relevance_score":     0.0,
                  "trust_score":         0.5,
                  "verification_status": "candidate",
                  "source_type":         "mcp_web",
              })

          return results
      ```

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\mcp_search\normalizer.py`

      Verify: `python -c "from app.mcp_search.normalizer import normalize_mcp_response; print('ok')"` — prints `ok`.

---

- [ ] 5. Create `app/mcp_search/search.py`

      High-level function that orchestrates the MCP call: calls `MCPClient.ask()`, normalizes with `normalize_mcp_response()`, and returns the result list. This is the only function called from `app/api/routes/search.py`.

      ```python
      from __future__ import annotations
      import logging
      from app.mcp_search.client import MCPClient
      from app.mcp_search.normalizer import normalize_mcp_response
      from app.mcp_search.exceptions import MCPUnavailable

      log = logging.getLogger(__name__)

      async def mcp_web_search(client: MCPClient, query: str) -> list[dict]:
          """
          Run a web search via MCP and return normalized result dicts.

          Args:
              client: a started MCPClient instance
              query:  the search query string

          Returns:
              List of result dicts compatible with ResultItem schema.
              Empty list if MCP is unavailable or returns no results.

          Raises:
              MCPUnavailable: propagated from MCPClient.ask() so the caller
                              can decide whether to fall through to Groq.
          """
          raw = await client.ask(question=query, mode="fast")
          results = normalize_mcp_response(raw)
          log.info(
              "MCP web search: query=%r → %d results (answer=%s)",
              query[:60], len(results), bool(raw.get("answer")),
          )
          return results
      ```

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\mcp_search\search.py`

      Verify: `python -c "from app.mcp_search.search import mcp_web_search; print('ok')"` — prints `ok`.

---

- [ ] 6. Create `app/mcp_search/__init__.py`

      Re-export the public API so callers can use `from app.mcp_search import MCPClient, mcp_web_search, MCPUnavailable`.

      ```python
      from app.mcp_search.client import MCPClient
      from app.mcp_search.search import mcp_web_search
      from app.mcp_search.exceptions import MCPError, MCPUnavailable
      from app.mcp_search.normalizer import normalize_mcp_response

      __all__ = ["MCPClient", "mcp_web_search", "MCPError", "MCPUnavailable", "normalize_mcp_response"]
      ```

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\mcp_search\__init__.py`

      Verify: `python -c "from app.mcp_search import MCPClient, mcp_web_search, MCPUnavailable; print('ok')"` — prints `ok`.

---

- [ ] 7. Add 3 new settings to `app/core/config.py`

      Add these three fields to the `Settings` class (after the Groq block, before the sector classifier block):

      ```python
      # MCP web search fallback (Step 7.5 — after Go stubs, before Groq)
      mcp_base_url: str = "http://mcp-search:8000"
      mcp_token: str = ""                          # Bearer token; empty = no auth
      mcp_timeout_seconds: float = 15.0
      ```

      The defaults work for Docker Compose. When `mcp_base_url` is empty, the Python service skips MCP gracefully.

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\core\config.py`

      Verify: `python -c "from app.core.config import get_settings; s = get_settings(); print(s.mcp_base_url, s.mcp_token, s.mcp_timeout_seconds)"` — prints `http://mcp-search:8000  15.0`.

---

- [ ] 8. Wire `MCPClient` in `app/main.py` lifespan

      Add the following import at the top of `main.py` (after existing service imports):

      ```python
      from app.mcp_search import MCPClient
      ```

      Inside `lifespan()`, after the `app.state.groq = GroqService.from_settings(s)` line, add:

      ```python
      # MCP web search client (Step 7.5 — free web search before Groq fallback)
      _mcp_client = MCPClient(
          base_url=s.mcp_base_url,
          token=s.mcp_token,
          timeout=s.mcp_timeout_seconds,
      )
      await _mcp_client.start()
      app.state.mcp = _mcp_client
      log.info("MCPClient ready — base_url=%s", s.mcp_base_url)
      ```

      Inside the `yield` block's cleanup section (after `await http.aclose()`), add:

      ```python
      await _mcp_client.stop()
      ```

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\main.py`

      Verify: `python -c "from app.main import app; print('ok')"` — prints `ok` (import-time only; no I/O called).

---

- [ ] 9. Insert step 7.5 MCP block into `app/api/routes/search.py`

      This is the core pipeline change. The goal is:

      **Before (current):**
      ```
      step 8: score + process
      step 9b: _no_useful_results → Groq fallback
      ```

      **After (new):**
      ```
      step 8: score + process
      step 7.5: _no_useful_results → MCP web search → replace processed
      step 9b: _no_useful_results (again, now on MCP results) → Groq fallback
      ```

      **Changes to make:**

      **a. Add import at top of `search.py`** (after the existing `from app.services.groq_service import ...` line):

      ```python
      from app.mcp_search import MCPClient, mcp_web_search, MCPUnavailable
      ```

      **b. Add helper to get MCPClient from app state** (after `_get_groq`):

      ```python
      def _get_mcp(request: Request) -> MCPClient | None:
          return getattr(request.app.state, "mcp", None)
      ```

      **c. In the `search()` route function**, add `mcp: MCPClient | None = _get_mcp(request)` after the existing `groq: GroqService | None = _get_groq(request)` line.

      **d. Replace the existing `# 9b. Empty Go results → Groq fallback` block** with the following two-stage block. The existing `_no_useful_results` helper stays exactly where it is (before this block):

      ```python
      # 7.5 MCP web search — fires when Go/Rust return only domain-only stubs.
      # Placed BEFORE Groq so live web results are preferred over AI-generated answers.
      mcp_used = False
      if _no_useful_results(processed) and mcp and mcp.available():
          try:
              mcp_results = await mcp_web_search(mcp, body.query)
              if mcp_results:
                  processed = mcp_results
                  mcp_used  = True
                  log.info("MCP web search returned %d results — skipping Groq", len(mcp_results))
                  # Regenerate summary text from MCP results
                  if rag:
                      summary_text = await rag.answer(normalized, processed)
                  elif llm:
                      summary_text = await llm.summarize_results(normalized, processed)
              else:
                  log.info("MCP web search returned 0 results — falling through to Groq")
          except MCPUnavailable as mcp_exc:
              log.warning("MCP unavailable (%s) — falling through to Groq", mcp_exc)

      # 9b. Groq fallback — only if MCP was not used OR MCP also returned nothing.
      groq_answer_fallback: str | None = None
      expansion_fallback:   dict | None = None
      if not mcp_used and _no_useful_results(processed) and groq and groq.available():
          try:
              fb_result            = await groq.answer(body.query)
              groq_answer_fallback = fb_result.answer
              summary_text         = groq_answer_fallback
              log.info("Groq answered empty-results query — model=%s", fb_result.model)
              if expander:
                  try:
                      expansion_fallback = await expander.expand(normalized, groq, json_clf)
                  except Exception as exp_err:
                      log.warning("KnowledgeExpander (empty-results) failed: %s", exp_err)
          except GroqUnavailable as exc:
              log.info("Groq empty-results fallback unavailable: %s", exc)
      ```

      Note: remove the original `groq_answer_fallback` and `expansion_fallback` variable declarations that were above the old Groq block — the new block declares them itself.

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\api\routes\search.py`

      Verify: `python -c "from app.api.routes.search import router; print('ok')"` — prints `ok`.

---

- [ ] 10. Add `mcp-search` service to `ai-search-engine/docker-compose.yml`

      Add the following service block **before** the `python-service` service. The image must be built from source because no Docker Hub image exists (confirmed by inspection report).

      The service must start with `--transport streamable-http --host 0.0.0.0 --port 8000` to expose the HTTP API.

      The Python service's host port 8000 is already taken, so map `mcp-search` to host port **8001**.

      ```yaml
      # ── MCP Web Search (free-search-mcp v1.0.1) ─────────────────────────────
      mcp-search:
        build:
          context: ./mcp-search
          dockerfile: Dockerfile
        container_name: ai_mcp_search
        restart: unless-stopped
        command: ["--transport", "streamable-http", "--host", "0.0.0.0", "--port", "8000"]
        environment:
          SEARCH_MCP_HTTP_TOKEN: ${MCP_TOKEN:-}
          SEARCH_MCP_HTTP_HOST: "0.0.0.0"
          SEARCH_MCP_HTTP_PORT: "8000"
        ports:
          - "8001:8000"
        healthcheck:
          test: ["CMD-SHELL", "curl -sf http://localhost:8000/v1/ask -X POST -H 'Content-Type: application/json' -d '{\"question\":\"test\",\"mode\":\"direct\"}' || exit 1"]
          interval: 30s
          timeout: 10s
          retries: 3
          start_period: 15s
      ```

      Also add `mcp-search` to `python-service.depends_on`:

      ```yaml
      depends_on:
        postgres:
          condition: service_healthy
        go-service:
          condition: service_healthy
        mcp-search:
          condition: service_started
      ```

      And add the three new MCP env vars to `python-service.environment`:

      ```yaml
      MCP_BASE_URL: ${MCP_BASE_URL:-http://mcp-search:8000}
      MCP_TOKEN: ${MCP_TOKEN:-}
      MCP_TIMEOUT_SECONDS: ${MCP_TIMEOUT_SECONDS:-15.0}
      ```

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\ai-search-engine\docker-compose.yml`

      Verify: `docker compose config` from the `ai-search-engine` directory exits 0 with no YAML errors.

---

- [ ] 11. Create `ai-search-engine/mcp-search/` build context

      The MCP Docker image must be built from source. Create a minimal build context that clones and builds the repo. The Dockerfile uses a multi-stage Rust build as documented in the inspection report.

      Create `ai-search-engine/mcp-search/Dockerfile`:

      ```dockerfile
      # Stage 1 — clone and build the Rust binary
      FROM rust:1.98-slim-bookworm AS builder
      RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*
      WORKDIR /src
      RUN git clone --depth 1 --branch v1.0.1 \
          https://github.com/sweetcornna/free-search-mcp.git .
      RUN cargo build --release

      # Stage 2 — minimal runtime image
      FROM gcr.io/distroless/cc-debian12:nonroot
      COPY --from=builder /src/target/release/free-search-mcp /usr/local/bin/free-search-mcp
      EXPOSE 8000
      ENTRYPOINT ["/usr/local/bin/free-search-mcp"]
      ```

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\ai-search-engine\mcp-search\Dockerfile`

      Verify: `docker build -t free-search-mcp-test ai-search-engine/mcp-search/` exits 0 (requires internet + Docker; run this manually to validate before full compose up).

---

- [ ] 12. Add 3 new env vars to `ai-search-engine/.env`

      Append to the end of the file (after the existing `SECTOR_CLASSIFY_TOP_K=30` line):

      ```dotenv
      # ── MCP Web Search (Step 7.5 — free web search before Groq fallback) ─────
      MCP_BASE_URL=http://mcp-search:8000
      MCP_TOKEN=
      MCP_TIMEOUT_SECONDS=15.0
      ```

      `MCP_TOKEN` is intentionally blank — the default MCP server pool needs no key. Set it to a random secret if the MCP container is exposed externally.

      Files: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\ai-search-engine\.env`

      Verify: `python -c "from dotenv import dotenv_values; d = dotenv_values('.env'); assert 'MCP_BASE_URL' in d; print('ok')"` from `ai-search-engine/` — prints `ok`.

---

- [ ] 13. Create test file `tests/test_mcp_search.py`

      All tests are pure unit tests — no live MCP service, no Docker required. Uses `unittest.mock` following the existing pattern in `test_phase2c.py`.

      Test coverage (6 cases):

      1. **MCP connection / `available()`** — `MCPClient.available()` returns `True` when `base_url` is set, `False` when empty.
      2. **Successful web search** — `MCPClient.ask()` returns a valid `AskResponse` dict; `mcp_web_search()` returns a non-empty list of normalized dicts.
      3. **Result normalization** — `normalize_mcp_response()` maps `passages[*].text` → `description`, `passages[*].score` → `similarity_score`, `source_type` = `"mcp_web"`.
      4. **Duplicate removal** — two passages with the same URL produce one result dict.
      5. **MCP timeout/unavailable fallback** — when `MCPClient.ask()` raises `MCPUnavailable`, `mcp_web_search()` propagates `MCPUnavailable`; the route-level handler catches it and falls through to Groq.
      6. **Existing search still works without MCP** — when `app.state.mcp` is `None`, the search route completes normally (no `AttributeError`).

      File: `c:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\tests\test_mcp_search.py`

      Verify: `pytest tests/test_mcp_search.py -v` from the `python-query-service-corrected` directory — all 6 tests pass.

---

## Summary of files created / modified

### New files
| File | Purpose |
|------|---------|
| `app/mcp_search/__init__.py` | Public re-exports |
| `app/mcp_search/exceptions.py` | `MCPError`, `MCPUnavailable` |
| `app/mcp_search/config.py` | `MCPConfig` dataclass |
| `app/mcp_search/client.py` | `MCPClient` — async httpx wrapper for `/v1/ask` |
| `app/mcp_search/normalizer.py` | `normalize_mcp_response()` — camelCase → ResultItem dicts |
| `app/mcp_search/search.py` | `mcp_web_search()` — orchestrates client + normalizer |
| `ai-search-engine/mcp-search/Dockerfile` | Multi-stage Rust build for the MCP image |
| `tests/test_mcp_search.py` | 6 focused unit tests |

### Modified files
| File | Change |
|------|--------|
| `app/core/config.py` | 3 new settings: `mcp_base_url`, `mcp_token`, `mcp_timeout_seconds` |
| `app/main.py` | `MCPClient` import + instantiation in lifespan + cleanup |
| `app/api/routes/search.py` | Import `MCPClient`/`mcp_web_search`/`MCPUnavailable`; `_get_mcp()` helper; Step 7.5 block before Groq block |
| `ai-search-engine/docker-compose.yml` | New `mcp-search` service; `python-service` env + depends_on update |
| `ai-search-engine/.env` | 3 new MCP env vars |

## Pipeline after this change

```
1.  Normalize query
2.  Classify intent
3a. JSON sector classifier
3b. pgvector DB classifier (fallback)
3c. Routing decision (known / unknown)
4.  Out-of-scope → Groq (unchanged)
5.  Coarse sector for Go
6.  Embedding topic analysis
7.  Go orchestrator → Go/Rust results
8.  Score + process results
↓
7.5 _no_useful_results(processed)?
    YES → POST http://mcp-search:8000/v1/ask
          → normalize_mcp_response()
          → replace processed with MCP results
          → regenerate summary_text
          → set mcp_used=True
    NO  → continue
↓
9b. not mcp_used AND _no_useful_results(processed)?
    YES → Groq fallback (unchanged behavior)
    NO  → skip Groq
↓
10. Persist to DB
11. Build SearchResponse
```
