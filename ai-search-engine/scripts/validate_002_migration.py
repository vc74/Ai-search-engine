"""
validate_002_migration.py
─────────────────────────
Static validation of database/migrations/002_200_sectors_and_queries.sql
against artifacts/sector_queries_2000.json.

Checks performed (all read-only, no DB connection required):
  1. SQL file exists and is well-formed (parseable line-by-line).
  2. Exactly 198 INSERT value tuples (sectors 3-200).
  3. Every sector ID 3-200 is present in the INSERT block.
  4. Each row's extracted name/code/parent_category matches the JSON.
  5. No sector_name or sector_code appears more than once.
  6. Sector IDs 1 and 2 are NOT in the INSERT block (handled via UPDATE).
  7. JSON artifact itself: 200 sectors, 2000 queries, 10 per sector, 0 dupes.
  8. sector_queries table definition and UNIQUE constraint are present.
  9. BEGIN / COMMIT are both present.
 10. setval call is present.
"""
import json
import re
from collections import Counter
from pathlib import Path

ROOT      = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "artifacts" / "sector_queries_2000.json"
SQL_PATH  = ROOT / "database" / "migrations" / "002_200_sectors_and_queries.sql"

PASS = "[PASS]"
FAIL = "[FAIL]"

errors   = []
warnings = []

def check(condition: bool, label: str, detail: str = "") -> None:
    tag = PASS if condition else FAIL
    line = f"  {tag} {label}"
    if detail:
        line += f"\n         {detail}"
    print(line)
    if not condition:
        errors.append(label + (f": {detail}" if detail else ""))

print("=" * 70)
print("STATIC VALIDATION: 002_200_sectors_and_queries.sql")
print("=" * 70)

# ── Load JSON ──────────────────────────────────────────────────────────────
print("\n[A] JSON artifact integrity")
check(JSON_PATH.exists(), "JSON artifact exists", str(JSON_PATH))

with open(JSON_PATH, encoding="utf-8") as fh:
    payload = json.load(fh)

queries_data: list[dict] = payload["queries"]
json_sectors: dict[int, dict] = {}
for q in queries_data:
    sid = q["sector_id"]
    if sid not in json_sectors:
        json_sectors[sid] = {
            "code":            q["sector_code"],
            "name":            q["sector_name"],
            "parent_category": q["parent_category"],
        }

query_counts  = Counter(q["sector_id"] for q in queries_data)
duplicate_texts = {t: c for t, c in Counter(q["query"] for q in queries_data).items() if c > 1}

check(len(json_sectors) == 200,              "JSON: exactly 200 unique sectors")
check(sorted(json_sectors) == list(range(1, 201)), "JSON: sector IDs continuous 1-200")
check(len(queries_data) == 2000,             "JSON: exactly 2,000 queries")
check(all(c == 10 for c in query_counts.values()), "JSON: exactly 10 queries per sector")
check(len(duplicate_texts) == 0,             "JSON: 0 duplicate query texts",
      f"{len(duplicate_texts)} dupes found" if duplicate_texts else "")

# ── Load SQL ───────────────────────────────────────────────────────────────
print("\n[B] SQL file integrity")
check(SQL_PATH.exists(), "SQL file exists", str(SQL_PATH))

sql_text = SQL_PATH.read_text(encoding="utf-8")

check("BEGIN;" in sql_text,  "SQL: BEGIN present")
check("COMMIT;" in sql_text, "SQL: COMMIT present")
check("setval(" in sql_text, "SQL: setval() present")

check("ADD COLUMN IF NOT EXISTS parent_category" in sql_text,
      "SQL: ALTER TABLE adds parent_category")
check("WHERE id = 1 AND sector_code = 'TECH'" in sql_text,
      "SQL: UPDATE for sector 1 (TECH) present")
check("WHERE id = 2 AND sector_code = 'MED'" in sql_text,
      "SQL: UPDATE for sector 2 (MED) present")

check("CREATE TABLE IF NOT EXISTS sector_queries" in sql_text,
      "SQL: sector_queries table definition present")
check("CONSTRAINT uq_sector_queries UNIQUE (sector_id, query_text)" in sql_text,
      "SQL: UNIQUE(sector_id, query_text) constraint present")
check("REFERENCES sectors(id) ON DELETE CASCADE" in sql_text,
      "SQL: sector_queries FK ON DELETE CASCADE present")
check("vector(384)" in sql_text,
      "SQL: vector(384) dimension correct")
check("CREATE INDEX IF NOT EXISTS idx_sector_queries_sector_id" in sql_text,
      "SQL: sector_id index present")
check("ON CONFLICT DO NOTHING" in sql_text,
      "SQL: INSERT uses ON CONFLICT DO NOTHING")

# ── Parse INSERT value tuples ─────────────────────────────────────────────
print("\n[C] INSERT block sector-by-sector verification")

# Extract the VALUES block between INSERT INTO sectors ... VALUES and ON CONFLICT
values_match = re.search(
    r"INSERT INTO sectors \(id, sector_name, sector_code, parent_category, is_active\)\s*VALUES\s*(.*?)\s*ON CONFLICT DO NOTHING",
    sql_text, re.DOTALL
)
check(values_match is not None, "SQL: INSERT block found")

sql_ids_found   = set()
sql_codes_found = set()
sql_names_found = set()
row_errors      = []

if values_match:
    raw_values = values_match.group(1).strip().rstrip(",")
    # Each tuple: (id, 'name', 'code', 'parent_category', true)
    # Match on the opening ( integer , for splitting
    tuples = re.findall(
        r"\(\s*(\d+)\s*,\s*'((?:[^']|'')*)'\s*,\s*'((?:[^']|'')*)'\s*,\s*'((?:[^']|'')*)'\s*,\s*true\s*\)",
        raw_values
    )
    check(len(tuples) == 198, f"SQL: exactly 198 INSERT rows (IDs 3-200)",
          f"Found {len(tuples)}")

    for row_id_str, sql_name, sql_code, sql_cat in tuples:
        row_id = int(row_id_str)
        # Un-escape SQL single-quote doubling
        sql_name = sql_name.replace("''", "'")
        sql_code = sql_code.replace("''", "'")
        sql_cat  = sql_cat.replace("''", "'")

        sql_ids_found.add(row_id)
        sql_codes_found.add(sql_code)
        sql_names_found.add(sql_name)

        # IDs 1 and 2 must NOT be in INSERT
        if row_id in (1, 2):
            row_errors.append(f"ID {row_id} must not be in INSERT block")
            continue

        j = json_sectors.get(row_id)
        if j is None:
            row_errors.append(f"ID {row_id} not in JSON")
            continue

        if sql_code != j["code"]:
            row_errors.append(f"ID {row_id} CODE sql='{sql_code}' json='{j['code']}'")
        if sql_name != j["name"]:
            row_errors.append(f"ID {row_id} NAME sql='{sql_name}' json='{j['name']}'")
        if sql_cat != j["parent_category"]:
            row_errors.append(f"ID {row_id} PARENT sql='{sql_cat}' json='{j['parent_category']}'")

    expected_ids = set(range(3, 201))
    missing_ids  = expected_ids - sql_ids_found
    extra_ids    = sql_ids_found - expected_ids

    check(len(row_errors)  == 0,  f"SQL: all 198 rows match JSON exactly",
          "; ".join(row_errors[:5]) if row_errors else "")
    check(len(missing_ids) == 0,  f"SQL: no missing sector IDs",
          f"Missing: {sorted(missing_ids)[:10]}" if missing_ids else "")
    check(len(extra_ids)   == 0,  f"SQL: no unexpected sector IDs (1&2 absent)",
          f"Extra: {sorted(extra_ids)}" if extra_ids else "")
    check(1 not in sql_ids_found and 2 not in sql_ids_found,
          "SQL: IDs 1 and 2 correctly absent from INSERT")
    check(len(sql_codes_found) == 198, "SQL: all 198 sector_codes are unique",
          f"Found {len(sql_codes_found)} unique")
    check(len(sql_names_found) == 198, "SQL: all 198 sector_names are unique",
          f"Found {len(sql_names_found)} unique")

# ── Summary ────────────────────────────────────────────────────────────────
print("\n" + "=" * 70)
if errors:
    print(f"VALIDATION FAILED — {len(errors)} error(s):")
    for e in errors:
        print(f"  ✗ {e}")
else:
    print("VALIDATION PASSED — all checks green, SQL is ready for review.")
print("=" * 70)
