"""
test_knowledge_expander.py
──────────────────────────
Unit tests for KnowledgeExpander, append_query, maybe_add_sector,
and JsonSectorClassifier.add_sector.

"""
from __future__ import annotations

import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock


def _run(coro):
    return asyncio.get_event_loop().run_until_complete(coro)


# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────

def _make_artifacts(tmp: Path, sectors: dict | None = None, queries: list | None = None):
    s = sectors or {"artificial_intelligence_machine_learning": "AI & ML — IT"}
    q = queries or ["how to train a neural network"]
    (tmp / "sectors.json").write_text(json.dumps(s, indent=2), encoding="utf-8")
    (tmp / "queries.json").write_text(json.dumps(q, indent=2), encoding="utf-8")



# append_query
# ─────────────────────────────────────────────────────────────────────────────

class TestAppendQuery(unittest.TestCase):

    def test_appends_new_query(self):
        from app.services.knowledge_expander import append_query
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "queries.json"
            p.write_text(json.dumps(["existing query"]), encoding="utf-8")
            added = _run(append_query(p, "brand new query"))
            self.assertTrue(added)
            result = json.loads(p.read_text(encoding="utf-8"))
            self.assertIn("brand new query", result)
            self.assertEqual(len(result), 2)

    def test_does_not_duplicate(self):
        from app.services.knowledge_expander import append_query
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "queries.json"
            p.write_text(json.dumps(["existing query"]), encoding="utf-8")
            added = _run(append_query(p, "Existing Query"))  # case-insensitive
            self.assertFalse(added)
            result = json.loads(p.read_text(encoding="utf-8"))
            self.assertEqual(len(result), 1)

    def test_empty_query_not_added(self):
        from app.services.knowledge_expander import append_query
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "queries.json"
            p.write_text(json.dumps([]), encoding="utf-8")
            added = _run(append_query(p, "   "))
            self.assertFalse(added)

    def test_preserves_existing_queries(self):
        from app.services.knowledge_expander import append_query
        originals = ["query a", "query b", "query c"]
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "queries.json"
            p.write_text(json.dumps(originals), encoding="utf-8")
            _run(append_query(p, "query d"))
            result = json.loads(p.read_text(encoding="utf-8"))
            for q in originals:
                self.assertIn(q, result)

    def test_missing_file_returns_false(self):
        from app.services.knowledge_expander import append_query
        p = Path("/nonexistent/path/queries.json")
        added = _run(append_query(p, "some query"))
        self.assertFalse(added)


# ─────────────────────────────────────────────────────────────────────────────

# KnowledgeExpander.expand

class TestKnowledgeExpanderExpand(unittest.TestCase):

    def test_expand_adds_query(self):
        from app.services.knowledge_expander import KnowledgeExpander
        with tempfile.TemporaryDirectory() as td:
            sp = Path(td) / "sectors.json"
            qp = Path(td) / "queries.json"
            sp.write_text(json.dumps({"existing": "desc"}), encoding="utf-8")
            qp.write_text(json.dumps([]), encoding="utf-8")
            exp = KnowledgeExpander(sp, qp)
            result = _run(exp.expand("best telescope for beginners"))
            self.assertTrue(result["query_added"])
            self.assertEqual(json.loads(qp.read_text(encoding="utf-8")),
                             ["best telescope for beginners"])
            self.assertEqual(set(result.keys()), {"query_added"})

    def test_expand_does_not_duplicate_query(self):
        from app.services.knowledge_expander import KnowledgeExpander
        with tempfile.TemporaryDirectory() as td:
            sp = Path(td) / "sectors.json"
            qp = Path(td) / "queries.json"
            sp.write_text(json.dumps({}), encoding="utf-8")
            qp.write_text(json.dumps(["same query"]), encoding="utf-8")
            exp = KnowledgeExpander(sp, qp)
            result = _run(exp.expand("same query"))
            self.assertFalse(result["query_added"])
            self.assertEqual(json.loads(qp.read_text(encoding="utf-8")),
                             ["same query"])


# JsonSectorClassifier.add_sector (hot-add to in-memory matrix)
# ─────────────────────────────────────────────────────────────────────────────

class TestAddSector(unittest.TestCase):

    def _make_clf(self, n: int = 3):
        import numpy as np
        from app.services.json_sector_classifier import JsonSectorClassifier
        model = MagicMock()
        # encode returns a fixed unit vector; different for each call
        model.encode = MagicMock(side_effect=lambda *a, **kw: (
            lambda v: v / (sum(x**2 for x in v)**0.5 or 1)
        )([(i + 0.1) for i in range(384)]))
        import numpy as np
        def encode_side(*args, **kwargs):
            v = np.ones(384, dtype="float32")
            v /= np.linalg.norm(v)
            return v
        model.encode.side_effect = encode_side

        sectors = [
            {"id": i, "sector_code": f"S{i}", "sector_name": f"Sector {i}",
             "parent_category": "Parent", "description": f"desc {i}"}
            for i in range(n)
        ]
        matrix = np.random.randn(n, 384).astype("float32")
        norms = np.linalg.norm(matrix, axis=1, keepdims=True)
        matrix = matrix / norms
        return JsonSectorClassifier(model=model, sectors=sectors, sector_matrix=matrix, threshold=0.45)

    def test_add_sector_increases_matrix_size(self):
        import numpy as np
        clf = self._make_clf(n=3)
        self.assertEqual(clf._matrix.shape[0], 3)
        new_sec = {"id": 3, "sector_code": "NEW", "sector_name": "New Sector",
                   "parent_category": "Parent", "description": "New — Parent"}
        clf.add_sector(new_sec)
        self.assertEqual(clf._matrix.shape[0], 4)
        self.assertEqual(len(clf._sectors), 4)

    def test_add_sector_is_findable_by_classify(self):
        import numpy as np
        clf = self._make_clf(n=1)
        new_sec = {"id": 1, "sector_code": "ASTRO", "sector_name": "Astronomy",
                   "parent_category": "Science", "description": "Astronomy — Science"}
        clf.add_sector(new_sec)
        result = clf.classify("star telescope galaxy")
        # Must have 2 candidates (original + new)
        self.assertEqual(len(result.top3), 2)

    def test_original_sectors_unchanged_after_add(self):
        clf = self._make_clf(n=5)
        original_names = [s["sector_name"] for s in clf._sectors]
        new_sec = {"id": 5, "sector_code": "X", "sector_name": "New",
                   "parent_category": "P", "description": "d"}
        clf.add_sector(new_sec)
        for name in original_names:
            self.assertIn(name, [s["sector_name"] for s in clf._sectors])


if __name__ == "__main__":
    unittest.main()
