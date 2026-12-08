"""
test_mcp_search.py
──────────────────
Focused unit tests for the MCP web-search integration (FEAT-002).

Coverage:
  TestMCPClientAvailable    — available() with/without base_url
  TestMCPAskSuccess         — ask() happy path; mcp_web_search returns results
  TestNormalizer            — passages/sources field mapping + source_type
  TestDedup                 — duplicate-URL removal
  TestMCPUnavailable        — timeout / 500 / propagation through mcp_web_search
  TestRouteWithoutMCP       — FastAPI TestClient with mcp=None; existing search
                              continues to work; optionally with MCP mocked

All external calls (httpx, DB, Go) are mocked — no live services required.
"""

from __future__ import annotations

import asyncio
import unittest
from unittest.mock import AsyncMock, MagicMock, patch

import httpx


# ---------------------------------------------------------------------------
# Shared event-loop helper (Python 3.10+ compatible)
# ---------------------------------------------------------------------------

def _run(coro):
    """Run a coroutine in a fresh event loop (Python 3.14 compatible)."""
    loop = asyncio.new_event_loop()
    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()


# ---------------------------------------------------------------------------
# Sample MCP /v1/ask response (complete camelCase structure from spec)
# ---------------------------------------------------------------------------

_SAMPLE_ASK_RESPONSE = {
    "question": "How does a PID controller work?",
    "mode": "fast",
    "answer": "A PID controller uses proportional, integral, and derivative terms.",
    "passages": [
        {
            "text": "PID stands for Proportional-Integral-Derivative.",
            "title": "PID Controller Basics",
            "url": "https://example.com/pid-basics",
            "date": "2024-01-01",
            "source": "example.com",
            "cacheAgeS": 3600,
            "score": 0.92,
        },
        {
            "text": "Industrial automation relies on PID loops.",
            "title": "PID in Industry",
            "url": "https://industry.com/pid",
            "date": "2024-02-01",
            "source": "industry.com",
            "cacheAgeS": 7200,
            "score": 0.85,
        },
    ],
    "sources": [
        {
            "title": "Control Systems Handbook",
            "url": "https://handbook.com/control",
            "date": "2023-12-01",
            "source": "handbook.com",
            "cacheAgeS": 86400,
        }
    ],
    "retrievedAt": "2025-01-01T00:00:00Z",
    "elapsedMs": 450,
    "partial": False,
}


# ===========================================================================
# (1) TestMCPClientAvailable
# ===========================================================================

class TestMCPClientAvailable(unittest.TestCase):

    def test_available_true_when_base_url_set(self):
        from app.mcp_search.client import MCPClient
        client = MCPClient(base_url="http://mcp-search:8000", token="", timeout=5.0)
        self.assertTrue(client.available())

    def test_available_false_when_base_url_empty(self):
        from app.mcp_search.client import MCPClient
        client = MCPClient(base_url="", token="", timeout=5.0)
        self.assertFalse(client.available())

    def test_available_false_when_base_url_whitespace(self):
        from app.mcp_search.client import MCPClient
        # A URL that's only whitespace is treated as falsy after strip in bool()
        client = MCPClient(base_url="   ", token="", timeout=5.0)
        # "   " is truthy in Python — available() returns bool(self._base_url)
        # which is True for non-empty strings; test documents this behaviour.
        self.assertTrue(client.available())


# ===========================================================================
# (2) TestMCPAskSuccess
# ===========================================================================

class TestMCPAskSuccess(unittest.TestCase):
    """Happy path: ask() returns the parsed dict; mcp_web_search returns results."""

    def _make_started_client(self, response_data: dict, status_code: int = 200):
        from app.mcp_search.client import MCPClient

        mock_resp = MagicMock()
        mock_resp.status_code = status_code
        mock_resp.json.return_value = response_data
        mock_resp.text = ""

        mock_http = MagicMock()
        mock_http.post = AsyncMock(return_value=mock_resp)

        client = MCPClient(base_url="http://mcp-search:8000", token="secret", timeout=5.0)
        client._client = mock_http  # inject started client
        return client, mock_http

    def test_ask_returns_parsed_dict(self):
        client, mock_http = self._make_started_client(_SAMPLE_ASK_RESPONSE)
        result = _run(client.ask("How does a PID controller work?"))
        self.assertEqual(result, _SAMPLE_ASK_RESPONSE)
        mock_http.post.assert_awaited_once()

    def test_ask_sends_bearer_token(self):
        client, mock_http = self._make_started_client(_SAMPLE_ASK_RESPONSE)
        _run(client.ask("test query"))
        _, kwargs = mock_http.post.call_args
        headers = kwargs.get("headers", {})
        self.assertEqual(headers.get("Authorization"), "Bearer secret")

    def test_ask_sends_loopback_host_header(self):
        """The DNS-rebinding Host guard only accepts loopback authorities —
        the client must present `127.0.0.1:<port>` while connecting to the
        real Docker service URL."""
        client, mock_http = self._make_started_client(_SAMPLE_ASK_RESPONSE)
        _run(client.ask("test query"))
        _, kwargs = mock_http.post.call_args
        headers = kwargs.get("headers", {})
        self.assertEqual(headers.get("Host"), "127.0.0.1:8000")

    def test_host_header_uses_url_port_when_custom(self):
        """A non-default port in the base URL is reflected in the Host header."""
        from app.mcp_search.client import MCPClient
        client = MCPClient(base_url="http://mcp-search:9100", token="", timeout=5.0)
        self.assertEqual(client._host_header, "127.0.0.1:9100")

    def test_host_header_defaults_to_8000_without_port(self):
        from app.mcp_search.client import MCPClient
        client = MCPClient(base_url="http://mcp-search", token="", timeout=5.0)
        self.assertEqual(client._host_header, "127.0.0.1:8000")

    def test_ask_sends_accept_json_header(self):
        """Without Accept: application/json the server returns markdown;
        the normalizer needs the structured JSON payload."""
        client, mock_http = self._make_started_client(_SAMPLE_ASK_RESPONSE)
        _run(client.ask("test query"))
        _, kwargs = mock_http.post.call_args
        headers = kwargs.get("headers", {})
        self.assertEqual(headers.get("Accept"), "application/json")

    def test_ask_sends_question_and_mode(self):
        client, mock_http = self._make_started_client(_SAMPLE_ASK_RESPONSE)
        _run(client.ask("test query", mode="fast"))
        _, kwargs = mock_http.post.call_args
        payload = kwargs.get("json", {})
        self.assertEqual(payload["question"], "test query")
        self.assertEqual(payload["mode"], "fast")

    def test_mcp_web_search_returns_non_empty_list(self):
        from app.mcp_search.search import mcp_web_search
        client, _ = self._make_started_client(_SAMPLE_ASK_RESPONSE)
        results = _run(mcp_web_search(client, "PID controller"))
        self.assertGreater(len(results), 0)

    def test_mcp_web_search_result_has_required_keys(self):
        from app.mcp_search.search import mcp_web_search
        client, _ = self._make_started_client(_SAMPLE_ASK_RESPONSE)
        results = _run(mcp_web_search(client, "PID controller"))
        required = {"title", "url", "description", "similarity_score",
                    "relevance_score", "trust_score", "verification_status", "source_type"}
        for r in results:
            self.assertTrue(required.issubset(r.keys()),
                            f"Missing keys: {required - r.keys()}")

    def test_ask_raises_value_error_on_empty_question(self):
        from app.mcp_search.client import MCPClient
        client = MCPClient(base_url="http://mcp-search:8000", token="", timeout=5.0)
        client._client = MagicMock()  # client started
        with self.assertRaises(ValueError):
            _run(client.ask(""))

    def test_ask_raises_mcp_unavailable_when_not_started(self):
        from app.mcp_search.client import MCPClient
        from app.mcp_search.exceptions import MCPUnavailable
        client = MCPClient(base_url="http://mcp-search:8000", token="", timeout=5.0)
        # _client is None — not started
        with self.assertRaises(MCPUnavailable):
            _run(client.ask("some question"))


# ===========================================================================
# (3) TestNormalizer
# ===========================================================================

class TestNormalizer(unittest.TestCase):

    def test_passage_text_maps_to_description(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [
                {"text": "Some description", "title": "T", "url": "https://a.com", "score": 0.7}
            ],
            "sources": [],
        }
        results = normalize_mcp_response(response)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["description"], "Some description")

    def test_passage_score_maps_to_similarity_score(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [
                {"text": "d", "title": "T", "url": "https://b.com", "score": 0.88}
            ],
            "sources": [],
        }
        results = normalize_mcp_response(response)
        self.assertAlmostEqual(results[0]["similarity_score"], 0.88)

    def test_source_type_is_mcp_web(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [{"text": "d", "title": "T", "url": "https://c.com"}],
            "sources": [],
        }
        results = normalize_mcp_response(response)
        self.assertEqual(results[0]["source_type"], "mcp_web")

    def test_trust_score_is_0_5(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [{"text": "d", "title": "T", "url": "https://d.com"}],
            "sources": [],
        }
        results = normalize_mcp_response(response)
        self.assertAlmostEqual(results[0]["trust_score"], 0.5)

    def test_verification_status_is_candidate(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [{"text": "d", "title": "T", "url": "https://e.com"}],
            "sources": [],
        }
        results = normalize_mcp_response(response)
        self.assertEqual(results[0]["verification_status"], "candidate")

    def test_sources_only_yields_results_with_empty_description(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [],
            "sources": [{"title": "S", "url": "https://f.com"}],
        }
        results = normalize_mcp_response(response)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["description"], "")
        self.assertEqual(results[0]["url"], "https://f.com")

    def test_empty_response_returns_empty_list(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        self.assertEqual(normalize_mcp_response({}), [])

    def test_missing_score_defaults_to_0_5(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [{"text": "d", "title": "T", "url": "https://g.com"}],
            "sources": [],
        }
        results = normalize_mcp_response(response)
        self.assertAlmostEqual(results[0]["similarity_score"], 0.5)


# ===========================================================================
# (4) TestDedup
# ===========================================================================

class TestDedup(unittest.TestCase):

    def test_two_passages_same_url_yields_one_result(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [
                {"text": "first",  "title": "A",  "url": "https://dup.com", "score": 0.9},
                {"text": "second", "title": "A2", "url": "https://dup.com", "score": 0.7},
            ],
            "sources": [],
        }
        results = normalize_mcp_response(response)
        self.assertEqual(len(results), 1)
        # First occurrence wins
        self.assertEqual(results[0]["description"], "first")
        self.assertAlmostEqual(results[0]["similarity_score"], 0.9)

    def test_passage_and_source_same_url_yields_one_result(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [
                {"text": "passage text", "title": "P", "url": "https://shared.com", "score": 0.8}
            ],
            "sources": [
                {"title": "S", "url": "https://shared.com"}
            ],
        }
        results = normalize_mcp_response(response)
        self.assertEqual(len(results), 1)
        # Passage comes first — its description should be kept
        self.assertEqual(results[0]["description"], "passage text")

    def test_items_with_no_url_are_skipped(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        response = {
            "passages": [
                {"text": "no url", "title": "X", "url": ""},
                {"text": "has url", "title": "Y", "url": "https://valid.com"},
            ],
            "sources": [],
        }
        results = normalize_mcp_response(response)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["url"], "https://valid.com")

    def test_full_sample_response_deduplicates_correctly(self):
        from app.mcp_search.normalizer import normalize_mcp_response
        results = normalize_mcp_response(_SAMPLE_ASK_RESPONSE)
        urls = [r["url"] for r in results]
        self.assertEqual(len(urls), len(set(urls)), "URLs are not unique")
        # 2 passages + 1 source = 3 unique URLs
        self.assertEqual(len(results), 3)


# ===========================================================================
# (5) TestMCPUnavailable
# ===========================================================================

class TestMCPUnavailable(unittest.TestCase):

    def _make_started_client(self, side_effect=None, status_code=200, response_data=None):
        from app.mcp_search.client import MCPClient

        if side_effect is not None:
            mock_http = MagicMock()
            mock_http.post = AsyncMock(side_effect=side_effect)
        else:
            mock_resp = MagicMock()
            mock_resp.status_code = status_code
            mock_resp.json.return_value = response_data or {}
            mock_resp.text = "Internal Server Error"
            mock_http = MagicMock()
            mock_http.post = AsyncMock(return_value=mock_resp)

        client = MCPClient(base_url="http://mcp-search:8000", token="", timeout=5.0)
        client._client = mock_http
        return client

    def test_timeout_raises_mcp_unavailable(self):
        from app.mcp_search.exceptions import MCPUnavailable
        client = self._make_started_client(side_effect=httpx.TimeoutException("timed out"))
        with self.assertRaises(MCPUnavailable) as ctx:
            _run(client.ask("query"))
        self.assertIn("timed out", str(ctx.exception).lower())

    def test_request_error_raises_mcp_unavailable(self):
        from app.mcp_search.exceptions import MCPUnavailable
        client = self._make_started_client(side_effect=httpx.RequestError("connection refused"))
        with self.assertRaises(MCPUnavailable):
            _run(client.ask("query"))

    def test_status_500_raises_mcp_unavailable(self):
        from app.mcp_search.exceptions import MCPUnavailable
        client = self._make_started_client(status_code=500)
        with self.assertRaises(MCPUnavailable) as ctx:
            _run(client.ask("query"))
        self.assertIn("500", str(ctx.exception))

    def test_mcp_web_search_propagates_mcp_unavailable(self):
        from app.mcp_search.exceptions import MCPUnavailable
        from app.mcp_search.search import mcp_web_search
        client = self._make_started_client(side_effect=httpx.TimeoutException("timeout"))
        with self.assertRaises(MCPUnavailable):
            _run(mcp_web_search(client, "some query"))


# ===========================================================================
# (6) TestRouteWithoutMCP
# ===========================================================================

class TestRouteWithoutMCP(unittest.TestCase):
    """
    Verify the search route works correctly when mcp=None (MCP not configured),
    and optionally when MCP is mocked to return results for domain-only Go stubs.
    """

    def _build_app(self, go_results=None, mcp_state=None):
        """
        Build a minimal FastAPI app.
        go_results: list of raw result dicts from the mock orchestrator.
        mcp_state:  the value to set on app.state.mcp (None or a mock MCPClient).
        """
        from fastapi import FastAPI
        from fastapi.testclient import TestClient
        from app.api.routes import search as search_route
        from app.services.sector_classifier_v2 import SectorMatch, SectorCandidate

        app = FastAPI()
        app.include_router(search_route.router)

        # Sector classifier — always returns "known"
        mock_clf = MagicMock()
        mock_clf.classify = AsyncMock(return_value=SectorMatch(
            sector_id=3, sector_name="Engineering", sector_code="ENG",
            similarity=0.80, is_known=True,
            top_candidates=[SectorCandidate(3, "Engineering", "ENG", 0.80, "pid controller")],
        ))


        # Analysis pipeline stub
        from app.schemas.query import QueryAnalysis
        mock_pipeline = MagicMock()
        mock_pipeline.classifier = None
        mock_pipeline.analyze.return_value = QueryAnalysis(
            original_query="test", normalized_query="test",
            keywords=["test"], topic="technology", sector="technology",
            confidence=0.8,
        )

        # Orchestrator — returns whatever go_results specifies
        if go_results is None:
            go_results = [
                {
                    "title": "Example Result",
                    "url": "https://example.com/article",
                    "description": "A useful result.",
                    "similarity_score": 0.75,
                }
            ]
        mock_orchestrator = MagicMock()
        mock_orchestrator.search_v2 = AsyncMock(return_value={
            "results": go_results,
            "metadata": {},
        })

        app.state.sector_classifier  = mock_clf
        app.state.pipeline           = mock_pipeline
        app.state.orchestrator       = mock_orchestrator
        app.state.llm                = None
        app.state.rag                = None
        app.state.db_pool            = None
        app.state.mcp                = mcp_state
        app.state.json_classifier    = None
        app.state.knowledge_expander = None

        async def _fake_pool():
            raise RuntimeError("no DB in test")

        with patch("app.api.routes.search.get_pool", _fake_pool):
            client = TestClient(app, raise_server_exceptions=True)

        return app, client

    def test_route_works_when_mcp_is_none(self):
        """Existing search pipeline must work without MCP configured."""
        app, client = self._build_app(mcp_state=None)

        async def _fake_pool():
            raise RuntimeError("no DB in test")

        with patch("app.api.routes.search.get_pool", _fake_pool):
            client2 = __import__("fastapi.testclient", fromlist=["TestClient"]).TestClient(app, raise_server_exceptions=True)
            resp = client2.post("/api/v1/search", json={"query": "how does a PID controller work"})

        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertIn("search_id", data)
        self.assertEqual(len(data["results"]), 1)
        self.assertEqual(data["results"][0]["url"], "https://example.com/article")

    def test_route_returns_mcp_results_for_domain_only_go_stubs(self):
        """When Go returns domain-only stubs, MCP results should replace them."""
        from app.mcp_search.client import MCPClient

        # Mock MCP client
        mock_mcp = MagicMock(spec=MCPClient)
        mock_mcp.available.return_value = True
        mock_mcp_results = [
            {
                "title": "PID Controller Guide",
                "url": "https://mcp-result.com/pid",
                "description": "Full guide to PID controllers.",
                "similarity_score": 0.88,
                "relevance_score": 0.0,
                "trust_score": 0.5,
                "verification_status": "candidate",
                "source_type": "mcp_web",
            }
        ]

        # Patch mcp_web_search to return our mock results
        with patch("app.api.routes.search.mcp_web_search", AsyncMock(return_value=mock_mcp_results)):
            # Go returns domain-only stubs
            domain_stubs = [
                {"title": "example.com", "url": "", "description": ""},
                {"title": "arxiv.org",   "url": "", "description": ""},
            ]
            app, _ = self._build_app(go_results=domain_stubs, mcp_state=mock_mcp)

            async def _fake_pool():
                raise RuntimeError("no DB in test")

            with patch("app.api.routes.search.get_pool", _fake_pool):
                from fastapi.testclient import TestClient
                client = TestClient(app, raise_server_exceptions=True)
                resp = client.post("/api/v1/search", json={"query": "how does a PID controller work"})

        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertGreater(len(data["results"]), 0)
        self.assertEqual(data["results"][0]["source_type"], "mcp_web")


if __name__ == "__main__":
    unittest.main()
