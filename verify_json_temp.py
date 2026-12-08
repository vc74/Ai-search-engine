# -*- coding: utf-8 -*-
import json, pathlib
from collections import Counter

A = pathlib.Path(r"C:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\ai-search-engine\artifacts")
s = json.loads((A/"sectors.json").read_text(encoding="utf-8"))
q = json.loads((A/"queries.json").read_text(encoding="utf-8"))

print("sectors.json  total_sectors:", s["total_sectors"])
print("queries.json  total_queries:", q["total_queries"])
print("sector sample:", {k: s["sectors"][0][k] for k in ["id","sector_code","sector_name","parent_category"]})
print("query  sample:", {k: q["queries"][0][k] for k in ["id","sector_id","sector_code","query_text"]})

ids = {sec["id"] for sec in s["sectors"]}
print("sector IDs 1-200 complete:", ids == set(range(1,201)))

c = Counter(qr["sector_id"] for qr in q["queries"])
bad = {k:v for k,v in c.items() if v != 10}
print("sectors with wrong query count:", bad if bad else "none - all exactly 10")
