import sys
import json
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

from utils.project_path import parse_project_path


if len(sys.argv) != 2:
    print("Usage: python extract_modules.py <project>")
    sys.exit(1)

meta = parse_project_path(sys.argv[1])
MODULES_DIR = meta["codebase_root"] / "modules"
OUT_DIR = meta["output_root"]
OUT_DIR.mkdir(parents=True, exist_ok=True)

if not MODULES_DIR.exists():
    print("⚠️  No modules folder found — skipping modules extraction")
    sys.exit(0)

modules = [p.name for p in MODULES_DIR.iterdir() if p.is_file()]

with open(OUT_DIR / "modules.json", "w") as f:
    json.dump(modules, f, indent=2)

print(f"✅ Extracted {len(modules)} modules for '{meta['project_id']}'")


# import ast
# import sys
# from pathlib import Path

# # ----------------------------------------
# # Ensure project root is on PYTHONPATH
# # ----------------------------------------
# ROOT = Path(__file__).resolve().parents[1]
# sys.path.insert(0, str(ROOT))

# from utils.storage import write_json

# # ----------------------------------------
# # Usage:
# # python tools/extract_modules.py investment_analysis
# # ----------------------------------------

# CODEBASE_NAME = sys.argv[1]

# CODEBASE = ROOT / "codebase" / CODEBASE_NAME / "modules"
# OUT = ROOT / "extracted" / CODEBASE_NAME / "modules.json"

# if not CODEBASE.exists():
#     print(f"⚠️  No modules folder found — skipping modules extraction")
#     sys.exit(0)

# modules_docs = []

# for file in sorted(CODEBASE.glob("*.py")):
#     try:
#         tree = ast.parse(file.read_text(encoding="utf-8"))
#     except SyntaxError as e:
#         print(f"⚠️ Skipping {file.name}: {e}")
#         continue

#     functions = []
#     imports = set()

#     for node in ast.walk(tree):
#         if isinstance(node, ast.FunctionDef):
#             functions.append({
#                 "function": node.name,
#                 "args": [a.arg for a in node.args.args],
#                 "docstring": ast.get_docstring(node)
#             })

#         if isinstance(node, ast.ImportFrom) and node.module:
#             imports.add(node.module)

#     modules_docs.append({
#         "file": file.name,
#         "functions": functions,
#         "imports": sorted(imports)
#     })

# write_json(OUT, modules_docs)

# print(f"✅ Extracted {len(modules_docs)} modules for '{CODEBASE_NAME}'")
