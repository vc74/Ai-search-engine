"""
test_phase2c.py
───────────────
Unit tests for Phase 2C: sector classifier v2 and MCP-only search routing.

All DB and external API calls are mocked — these tests run without a live
database, Docker, or external API credentials.

Test coverage:
  SectorClassifierV2.classify()
    - known query → correct SectorMatch
    - unknown / out-of-scope query → is_known=False
    - ambiguous query (near-threshold)
    - empty query
    - DB returns zero rows
    - DB raises exception

  SectorClassifierV2._aggregate()
    - max aggregation picks best-match row per sector
    - returns candidates sorted best-first

  Search route (FastAPI TestClient) — MCP-only architecture
    - known-sector query calls MCP, never Go
    - unknown-sector query calls MCP, never Go
    - MCP unavailable → 503, no Go fallback
    - MCP error → 503, no Go fallback
    - empty MCP results → 200, empty list
    - all results have source_type=mcp_web
    - schema fields present in both query types
    - Go orchestrator never imported in search route
"""

from __future__ import annotations

import asyncio
import unittest
from unittest.mock import AsyncMock, MagicMock, patch


# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────

def _run(coro):
    return asyncio.get_event_loop().run_until_complete(coro)


def _make_record(sector_id, sector_name, sector_code, query_text, similarity):
    return {
        "sector_id":   sector_id,
        "sector_name": sector_name,
        "sector_code": sector_code,
        "query_text":  query_text,
        "similarity":  similarity,
    }


# ─────────────────────────────────────────────────────────────────────────────
# SectorClassifierV2 — unit tests (no DB, no model)
# ─────────────────────────────────────────────────────────────────────────────

class TestSectorClassifierV2Aggregate(unittest.TestCase):

    def test_max_aggregation_picks_best_row_per_sector(self):
        from app.services.sector_classifier_v2 import SectorClassifierV2
        rows = [
            _make_record(3, "AI & ML", "AIML", "train a neural network", 0.82),
            _make_record(3, "AI & ML", "AIML", "deep learning tutorial", 0.75),
            _make_record(4, "NLP", "NLP", "text classification", 0.70),
        ]
        candidates = SectorClassifierV2._aggregate(rows)
        self.assertEqual(len(candidates), 2)
        self.assertEqual(candidates[0].sector_code, "AIML")
        self.assertAlmostEqual(candidates[0].best_similarity, 0.82)
        self.assertEqual(candidates[0].matching_query, "train a neural network")

    def test_sorted_best_first(self):
        from app.services.sector_classifier_v2 import SectorClassifierV2
        rows = [
            _make_record(10, "Web Dev",  "WEBD", "react hooks tutorial", 0.60),
            _make_record(3,  "AI & ML",  "AIML", "neural architecture",  0.88),
            _make_record(7,  "Security", "SEC",  "penetration testing",  0.72),
        ]
        candidates = SectorClassifierV2._aggregate(rows)
        sims = [c.best_similarity for c in candidates]
        self.assertEqual(sims, sorted(sims, reverse=True))

    def test_empty_rows_returns_empty_list(self):
        from app.services.sector_classifier_v2 import SectorClassifierV2
        self.assertEqual(SectorClassifierV2._aggregate([]), [])


class TestSectorClassifierV2Classify(unittest.TestCase):

    def _make_classifier(self, db_rows, threshold=0.45):
        from app.services.sector_classifier_v2 import SectorClassifierV2
        import numpy as np
        model = MagicMock()
        vec = np.ones(384, dtype="float32")
        vec /= np.linalg.norm(vec)
        model.encode.return_value = vec
        pool = MagicMock()
        pool.fetch = AsyncMock(return_value=db_rows)
        return SectorClassifierV2(model=model, pool=pool, threshold=threshold)

    def test_known_query_returns_correct_sector(self):
        rows = [
            _make_record(3, "AI & ML", "AIML", "train a neural network", 0.88),
            _make_record(4, "NLP",     "NLP",  "text classification",    0.70),
        ]
        clf   = self._make_classifier(rows, threshold=0.45)
        match = _run(clf.classify("how to train a transformer model"))
        self.assertTrue(match.is_known)
        self.assertEqual(match.sector_code, "AIML")
        self.assertAlmostEqual(match.similarity, 0.88)
        self.assertIsNotNone(match.sector_id)
        self.assertEqual(len(match.top_candidates), 2)

    def test_low_similarity_returns_is_known_false(self):
        rows = [
            _make_record(50, "Chemical Eng", "CHEME", "reaction kinetics",   0.30),
            _make_record(60, "Transport",    "TRAN",  "rail infrastructure", 0.28),
        ]
        clf   = self._make_classifier(rows, threshold=0.45)
        match = _run(clf.classify("what is the best pizza in New York"))
        self.assertFalse(match.is_known)
        self.assertEqual(match.sector_code, "CHEME")

    def test_empty_query_returns_unknown(self):
        clf   = self._make_classifier([], threshold=0.45)
        match = _run(clf.classify(""))
        self.assertFalse(match.is_known)
        self.assertIsNone(match.sector_id)
        self.assertEqual(match.sector_code, "UNKN")

    def test_whitespace_query_returns_unknown(self):
        clf   = self._make_classifier([], threshold=0.45)
        match = _run(clf.classify("   "))
        self.assertFalse(match.is_known)

    def test_db_zero_rows_returns_unknown(self):
        clf   = self._make_classifier([])
        match = _run(clf.classify("some valid query"))
        self.assertFalse(match.is_known)
        self.assertEqual(match.sector_code, "UNKN")
        self.assertAlmostEqual(match.similarity, 0.0)

    def test_pool_none_returns_unknown(self):
        from app.services.sector_classifier_v2 import SectorClassifierV2
        import numpy as np
        model = MagicMock()
        vec = np.ones(384, dtype="float32"); vec /= np.linalg.norm(vec)
        model.encode.return_value = vec
        clf   = SectorClassifierV2(model=model, pool=None, threshold=0.45)
        match = _run(clf.classify("cloud computing best practices"))
        self.assertFalse(match.is_known)
        self.assertEqual(match.sector_code, "UNKN")

    def test_db_exception_propagates(self):
        from app.services.sector_classifier_v2 import SectorClassifierV2
        import numpy as np
        model = MagicMock()
        vec = np.ones(384, dtype="float32"); vec /= np.linalg.norm(vec)
        model.encode.return_value = vec
        pool = MagicMock()
        pool.fetch = AsyncMock(side_effect=RuntimeError("connection lost"))
        clf = SectorClassifierV2(model=model, pool=pool, threshold=0.45)
        with self.assertRaises(RuntimeError):
            _run(clf.classify("some query"))

    def test_near_threshold_just_above_is_known(self):
        rows = [_make_record(3, "AI", "AIML", "neural net", 0.451)]
        clf   = self._make_classifier(rows, threshold=0.45)
        match = _run(clf.classify("neural network architecture"))
        self.assertTrue(match.is_known)

    def test_near_threshold_just_below_is_unknown(self):
        rows = [_make_record(3, "AI", "AIML", "neural net", 0.449)]
        clf   = self._make_classifier(rows, threshold=0.45)
        match = _run(clf.classify("neural network architecture"))
        self.assertFalse(match.is_known)


# ─────────────────────────────────────────────────────────────────────────────
# Search route — MCP-only architecture
# ─────────────────────────────────────────────────────────────────────────────

_DEFAULT_MCP_RAW = {
    "passages": [{
        "title": "MCP result",
        "url":   "https://mcp.example.com/article",
        "text":  "An MCP search result.",
        "score": 0.9,
    }],
    "sources": [],
}


class TestSearchRoute(unittest.TestCase):
    """
    Both known-sector and unknown-sector queries go directly to MCP.
    Go and Groq are never called.
    """

    def _build_app(self, sector_known=True, mcp_available=True,
                   mcp_raw=None, mcp_raises=False):
        from fastapi import FastAPI
        from app.api.routes import search as search_route
        from app.services.sector_classifier_v2 import SectorMatch, SectorCandidate
        from app.mcp_search.exceptions import MCPUnavailable

        app = FastAPI()
        app.include_router(search_route.router)

        # Sector classifier — metadata only
        mock_clf = MagicMock()
        if sector_known:
            mock_clf.classify = AsyncMock(return_value=SectorMatch(
                sector_id=3, sector_name="AI & ML", sector_code="AIML",
                similarity=0.87, is_known=True,
                top_candidates=[SectorCandidate(3, "AI & ML", "AIML", 0.87, "train")],
            ))
        else:
            mock_clf.classify = AsyncMock(return_value=SectorMatch(
                sector_id=None, sector_name="unknown", sector_code="UNKN",
                similarity=0.22, is_known=False, top_candidates=[],
            ))

        # MCP client
        mock_mcp = MagicMock()
        mock_mcp.available.return_value = mcp_available
        if mcp_raises:
            mock_mcp.ask = AsyncMock(side_effect=MCPUnavailable("MCP error"))
        else:
            mock_mcp.ask = AsyncMock(return_value=mcp_raw or _DEFAULT_MCP_RAW)

        app.state.mcp               = mock_mcp
        app.state.sector_classifier = mock_clf
        app.state.json_classifier   = None
        app.state.knowledge_expander = None
        app.state.llm               = None
        app.state.rag               = None
        app.state.db_pool           = None

        return app, mock_mcp

    def _post(self, app, query="how to train a neural network"):
        from fastapi.testclient import TestClient

        async def fake_pool():
            raise RuntimeError("no DB in test")

        with patch("app.api.routes.search.get_pool", fake_pool):
            c = TestClient(app, raise_server_exceptions=False)
            return c.post("/api/v1/search", json={"query": query})

    # ── 1. Known-sector query calls MCP, never Go ─────────────────────────────

    def test_known_sector_query_calls_mcp(self):
        app, mock_mcp = self._build_app(sector_known=True)
        resp = self._post(app, "how to train a neural network")
        self.assertEqual(resp.status_code, 200)
        mock_mcp.ask.assert_awaited_once()

    def test_known_sector_returns_mcp_result(self):
        app, _ = self._build_app(sector_known=True)
        resp = self._post(app, "how to train a neural network")
        data = resp.json()
        self.assertEqual(data["results"][0]["url"], "https://mcp.example.com/article")
        self.assertEqual(data["results"][0]["source_type"], "mcp_web")
        # sector_code is None because json_classifier is not wired in this stub
        # (sector classification is metadata-only; it does not gate MCP)
        self.assertIsNone(data["summary"]["sector_code"])

    # ── 2. Unknown-sector query also calls MCP, never Go ─────────────────────

    def test_unknown_sector_query_calls_mcp(self):
        app, mock_mcp = self._build_app(sector_known=False)
        resp = self._post(app, "best pizza in New York")
        self.assertEqual(resp.status_code, 200)
        mock_mcp.ask.assert_awaited_once()

    def test_unknown_sector_returns_mcp_result(self):
        app, _ = self._build_app(sector_known=False)
        resp = self._post(app, "best pizza in New York")
        data = resp.json()
        self.assertEqual(data["results"][0]["source_type"], "mcp_web")
        self.assertFalse(data["summary"]["is_known_sector"])

    # ── 3. MCP unavailable / error → 503, no fallback ────────────────────────

    def test_mcp_unavailable_returns_503(self):
        app, _ = self._build_app(mcp_available=False)
        resp = self._post(app, "some query")
        self.assertEqual(resp.status_code, 503)

    def test_mcp_error_returns_503(self):
        app, mock_mcp = self._build_app(mcp_raises=True)
        resp = self._post(app, "some query")
        self.assertEqual(resp.status_code, 503)
        mock_mcp.ask.assert_awaited_once()

    # ── 4. Empty MCP results → 200, empty list ────────────────────────────────

    def test_empty_mcp_results_returns_200_empty_list(self):
        app, _ = self._build_app(mcp_raw={"passages": [], "sources": []})
        resp = self._post(app, "unknown query")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["results"], [])
        self.assertEqual(data["summary"]["total_results"], 0)

    # ── 5. Go orchestrator never imported in search route ────────────────────

    def test_go_never_referenced_in_search_route(self):
        import ast
        from pathlib import Path
        src = (Path(__file__).parent.parent /
               "app" / "api" / "routes" / "search.py").read_text(encoding="utf-8")
        tree = ast.parse(src)
        imports = " ".join(ast.dump(n) for n in ast.walk(tree)
                           if isinstance(n, (ast.Import, ast.ImportFrom)))
        self.assertNotIn("orchestrator_client", imports)
        self.assertNotIn("OrchestratorClient",  imports)
        self.assertNotIn("groq_service",        imports)
        self.assertNotIn("GroqService",         imports)

    # ── 6. Schema fields present for both query types ─────────────────────────

    def test_response_schema_contains_required_fields(self):
        for known in (True, False):
            with self.subTest(known=known):
                app, _ = self._build_app(sector_known=known)
                resp = self._post(app, "cloud computing")
                self.assertEqual(resp.status_code, 200)
                data = resp.json()
                for key in ("search_id", "summary", "results"):
                    self.assertIn(key, data)
                for key in ("query", "normalized_query", "intent", "top_sector",
                            "total_results", "processing_time_ms"):
                    self.assertIn(key, data["summary"])


# ─────────────────────────────────────────────────────────────────────────────
# Threshold calibration
# ─────────────────────────────────────────────────────────────────────────────

class TestThresholdCalibrationReport(unittest.TestCase):

    def test_threshold_documented(self):
        from app.services.sector_classifier_v2 import DEFAULT_THRESHOLD
        self.assertGreaterEqual(DEFAULT_THRESHOLD, 0.40)
        self.assertLessEqual(DEFAULT_THRESHOLD, 0.60)


if __name__ == "__main__":
    unittest.main()
