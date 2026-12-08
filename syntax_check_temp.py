# -*- coding: utf-8 -*-
import ast, os, sys
files = [
    r"C:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\main.py",
    r"C:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\api\routes\search.py",
    r"C:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\services\json_sector_classifier.py",
    r"C:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\services\knowledge_expander.py",
    r"C:\Users\vaibh\OneDrive\Desktop\python-query-service-corrected\python-query-service-corrected\app\schemas\search.py",
]
ok = True
for f in files:
    try:
        ast.parse(open(f, encoding="utf-8").read())
        print("  PASS", os.path.basename(f))
    except SyntaxError as e:
        print("  FAIL", os.path.basename(f), str(e))
        ok = False
sys.exit(0 if ok else 1)
