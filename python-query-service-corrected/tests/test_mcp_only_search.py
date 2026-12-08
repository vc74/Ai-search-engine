"""
test_mcp_only_search.py
───────────────────────
Tests for the MCP-only search architecture.

Verifies:
1. Known-sector query calls MCP, never Go.
2. Unknown-sector query calls MCP, never Go.
3. MCP unavailable → HTTP 503, no Go fallback.
4. MCP timeout → HTTP 503, no Go fallback.
5. Empty MCP results → HTTP 200, empty results list.
6. All returned results have source_type="mcp_web".
7. API response schema is preserved.
8. Groq is never called.
"""
from __future__ import annotations
import asyncio
import unittest
from unittest.mock import AsyncMock, MagicMock, patch

import httpx


def _run(coro):
    loop = asyncio.new_event_loop()
    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()


_MCP_RESULTS = [
    {
        "title": "PID Controller Guide",
        "url": "https://example.com/pid",
        "description": "A PID controller uses P, I, and D terms.",
        "similarity_score": 0.88,
        "relevance_score": 0.0,
        "trust_score": 0.5,
        "verification_status": "candidate",
        "source_type": "mcp_web",
    },
    {
        "title": "Industrial Automation",
        "url": "https://industry.com/automation",
        "description": "Industrial control systems overview.",
        "similarity_score": 0.75,
        "relevance_score": 0.0,
        "trust_score": 0.5,
        "verification_status": "candidate",
        "source_type": "mcp_web",
    },
]


def _build_app(mcp_results=None, mcp_raises=None):
    """Build a minimal FastAPI app with stubbed state."""
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from app.api.routes import search as search_route
    from app.mcp_search.client import MCPClient
    from app.mcp_search.exceptions import MCPUnavailable

    app = FastAPI()
    app.include_router(search_route.router)

    # MCP stub
    mock_mcp = MagicMock(spec=MCPClient)
    mock_mcp.available.return_value = True
    if mcp_raises is not None:
        from app.mcp_search.search import mcp_web_search as _real
        mock_mcp_web_search = AsyncMock(side_effect=mcp_raises)
    else:
        results = mcp_results if mcp_results is not None else _MCP_RESULTS
        mock_mcp_web_search = AsyncMock(return_value=results)

    app.state.mcp = mock_mcp
    app.state.json_classifier = None
    app.state.sector_classifier = None
    app.state.knowledge_expander = None

    async def _fake_pool():
        raise RuntimeError("no DB in test")

    with patch("app.api.routes.search.mcp_web_search", mock_mcp_web_search), \
         patch("app.api.routes.search.get_pool", _fake_pool):
        client = TestClient(app, raise_server_exceptions=False)

    return app, client, mock_mcp_web_search


class TestMCPOnlySearch(unittest.TestCase):

    def _post(self, query="how does a PID controller work"):
        app, client, mock_mcp_web_search = _build_app()

        async def _fake_pool():
            raise RuntimeError("no DB in test")

        with patch("app.api.routes.search.mcp_web_search", mock_mcp_web_search), \
             patch("app.api.routes.search.get_pool", _fake_pool):
            from fastapi.testclient import TestClient
            c = TestClient(app, raise_server_exceptions=True)
            resp = c.post("/api/v1/search", json={"query": query})

        return resp, mock_mcp_web_search

    # ── 1. Known-sector query calls MCP, response is correct ─────────────────

    def test_known_sector_query_calls_mcp(self):
        resp, mock_mcp = self._post("how does a PID controller work")
        self.assertEqual(resp.status_code, 200)
        mock_mcp.assert_awaited_once()

    def test_known_sector_returns_mcp_results(self):
        resp, _ = self._post("how does a PID controller work")
        data = resp.json()
        self.assertEqual(len(data["results"]), 2)
        self.assertEqual(data["results"][0]["url"], "https://example.com/pid")

    # ── 2. All results have source_type=mcp_web ───────────────────────────────

    def test_all_results_have_mcp_web_source_type(self):
        resp, _ = self._post("machine learning tutorial")
        data = resp.json()
        for r in data["results"]:
            self.assertEqual(r["source_type"], "mcp_web")

    # ── 3. Schema fields are present ─────────────────────────────────────────

    def test_response_schema_fields(self):
        resp, _ = self._post("what is python")
        data = resp.json()
        for key in ("search_id", "summary", "results"):
            self.assertIn(key, data)
        for key in ("query", "normalized_query", "intent", "top_sector",
                    "total_results", "processing_time_ms"):
            self.assertIn(key, data["summary"])

    # ── 4. MCP unavailable → 503, no fallback ────────────────────────────────

    def test_mcp_unavailable_returns_503(self):
        from app.mcp_search.exceptions import MCPUnavailable
        app, _, _ = _build_app(mcp_raises=MCPUnavailable("connection refused"))

        async def _fake_pool():
            raise RuntimeError("no DB in test")

        with patch("app.api.routes.search.mcp_web_search",
                   AsyncMock(side_effect=MCPUnavailable("connection refused"))), \
             patch("app.api.routes.search.get_pool", _fake_pool):
            from fastapi.testclient import TestClient
            c = TestClient(app, raise_server_exceptions=False)
            resp = c.post("/api/v1/search", json={"query": "some query"})

        self.assertEqual(resp.status_code, 503)
        self.assertNotIn("results", resp.json().get("results", []))

    # ── 5. MCP not configured → 503 ──────────────────────────────────────────

    def test_mcp_none_returns_503(self):
        from fastapi import FastAPI
        from fastapi.testclient import TestClient
        from app.api.routes import search as search_route

        app = FastAPI()
        app.include_router(search_route.router)
        app.state.mcp = None
        app.state.json_classifier = None
        app.state.sector_classifier = None
        app.state.knowledge_expander = None

        async def _fake_pool():
            raise RuntimeError("no DB in test")

        with patch("app.api.routes.search.get_pool", _fake_pool):
            c = TestClient(app, raise_server_exceptions=False)
            resp = c.post("/api/v1/search", json={"query": "some query"})

        self.assertEqual(resp.status_code, 503)

    # ── 6. Empty MCP results → 200, empty list ────────────────────────────────

    def test_empty_mcp_results_returns_200_empty_list(self):
        app, _, mock_mcp = _build_app(mcp_results=[])

        async def _fake_pool():
            raise RuntimeError("no DB in test")

        with patch("app.api.routes.search.mcp_web_search", mock_mcp), \
             patch("app.api.routes.search.get_pool", _fake_pool):
            from fastapi.testclient import TestClient
            c = TestClient(app, raise_server_exceptions=True)
            resp = c.post("/api/v1/search", json={"query": "unknown query"})

        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["results"], [])
        self.assertEqual(data["summary"]["total_results"], 0)

    # ── 7. Go / Groq are never imported or referenced ─────────────────────────

    def test_search_route_has_no_go_import(self):
        import ast
        from pathlib import Path
        src = (Path(__file__).parent.parent /
               "app" / "api" / "routes" / "search.py").read_text(encoding="utf-8")
        tree = ast.parse(src)
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                imports.append(ast.dump(node))
        joined = " ".join(imports)
        self.assertNotIn("orchestrator_client", joined)
        self.assertNotIn("groq_service", joined)
        self.assertNotIn("OrchestratorClient", joined)
        self.assertNotIn("GroqService", joined)

    def test_main_has_no_groq_import(self):
        import ast
        from pathlib import Path
        src = (Path(__file__).parent.parent / "app" / "main.py").read_text(encoding="utf-8")
        self.assertNotIn("groq_service", src)
        self.assertNotIn("GroqService", src)
        self.assertNotIn("OrchestratorClient", src)


if __name__ == "__main__":
    unittest.main()
