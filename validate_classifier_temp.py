# -*- coding: utf-8 -*-
"""
Validate JsonSectorClassifier against 10 example queries.
Verifies 200 sectors, 2000 queries, and prints top-3 matches per query.
"""
import json, sys
from pathlib import Path

ARTIFACTS = Path(r"C:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\ai-search-engine\artifacts")
SVC_DIR   = Path(r"C:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected")
sys.path.insert(0, str(SVC_DIR))

# -- JSON integrity -----------------------------------------------------------
s = json.loads((ARTIFACTS / "sectors.json").read_text(encoding="utf-8"))
q = json.loads((ARTIFACTS / "queries.json").read_text(encoding="utf-8"))
assert s["total_sectors"] == 200,  f"Expected 200 sectors, got {s['total_sectors']}"
assert q["total_queries"] == 2000, f"Expected 2000 queries, got {q['total_queries']}"
ids = {sec["id"] for sec in s["sectors"]}
assert ids == set(range(1, 201)), "Sector IDs are not 1-200"
from collections import Counter
c = Counter(qr["sector_id"] for qr in q["queries"])
bad = {k: v for k, v in c.items() if v != 10}
assert not bad, f"Wrong query counts: {bad}"
print("JSON integrity: PASS  (200 sectors, 2000 queries, all 10/sector)")

# -- Build classifier ---------------------------------------------------------
print("Loading BGE model...", flush=True)
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("BAAI/bge-small-en-v1.5")
print("Model loaded.", flush=True)

from app.services.json_sector_classifier import build_json_classifier
clf = build_json_classifier(model=model, artifacts_dir=ARTIFACTS)
assert clf is not None, "build_json_classifier returned None"
print("JsonSectorClassifier built: PASS\n")

# -- 10 test queries ----------------------------------------------------------
TEST_QUERIES = [
    "How can I train a machine learning model using Python?",
    "What are the symptoms of type 2 diabetes?",
    "How does a photovoltaic cell convert sunlight to electricity?",
    "What is a leveraged buyout in private equity?",
    "Explain how blockchain smart contracts work in DeFi",
    "What is the pathophysiology of acute respiratory distress syndrome?",
    "How does hydraulic fracturing extract natural gas?",
    "Explain the standard model of particle physics",
    "What are the best practices for REST API design?",
    "What causes chronic kidney disease progression?",
]

print(f"{'Query':<58}  {'#1 Code':>7}  {'#1 Sim':>7}  {'#2 Code':>7}  {'#2 Sim':>7}  {'#3 Code':>7}  {'#3 Sim':>7}")
print("-" * 108)

all_top1_scores = []
for query in TEST_QUERIES:
    result = clf.classify(query, top_k=3)
    top = result.top3
    all_top1_scores.append(result.best_score)
    r1 = top[0] if len(top) > 0 else None
    r2 = top[1] if len(top) > 1 else None
    r3 = top[2] if len(top) > 2 else None
    print(
        f"{query[:57]:<58}  "
        f"{(r1.sector_code if r1 else '---'):>7}  {(r1.similarity if r1 else 0):>7.4f}  "
        f"{(r2.sector_code if r2 else '---'):>7}  {(r2.similarity if r2 else 0):>7.4f}  "
        f"{(r3.sector_code if r3 else '---'):>7}  {(r3.similarity if r3 else 0):>7.4f}"
    )

print()
print(f"Top-1 similarity range: {min(all_top1_scores):.4f} - {max(all_top1_scores):.4f}  "
      f"(all >= 0.45: {all(s >= 0.45 for s in all_top1_scores)})")

# -- Verify ML/Python query stays known (score > 0.45) ----------------------
ml_result = clf.classify("How can I train a machine learning model using Python?")
ml_score  = ml_result.best_score
assert ml_score >= 0.45, f"ML query score {ml_score:.4f} below threshold 0.45"
print(f"ML/Python query known-sector check: PASS  (similarity={ml_score:.4f})")
print("\nAll validation checks PASSED.")
