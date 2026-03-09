import sys
import json
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

from utils.project_path import parse_project_path


if len(sys.argv) != 2:
    print("Usage: python extract_utils.py <project>")
    sys.exit(1)

meta = parse_project_path(sys.argv[1])
UTILS_DIR = meta["codebase_root"] / "utils"
OUT_DIR = meta["output_root"]
OUT_DIR.mkdir(parents=True, exist_ok=True)

if not UTILS_DIR.exists():
    print("⚠️  No utils folder found — skipping utils extraction")
    sys.exit(0)

utils = [p.name for p in UTILS_DIR.iterdir() if p.is_file()]

with open(OUT_DIR / "utils.json", "w") as f:
    json.dump(utils, f, indent=2)

print(f"✅ Extracted utils documentation for '{meta['project_id']}'")


# import ast
# import sys
# from pathlib import Path

# from utils.storage import write_json

# # ----------------------------------------
# # Usage:
# # python tools/extract_utils.py esg_dashboard
# # ----------------------------------------

# CODEBASE_NAME = sys.argv[1]

# BASE = Path(__file__).resolve().parents[1]
# CODEBASE = BASE / "codebases" / CODEBASE_NAME / "utils"
# OUT = BASE / "extracted" / CODEBASE_NAME / "utils.json"

# if not CODEBASE.exists():
#     raise FileNotFoundError(f"Utils folder not found: {CODEBASE}")

# utils_docs = []

# for file in CODEBASE.glob("*.py"):
#     tree = ast.parse(file.read_text(encoding="utf-8"))

#     functions = []
#     for node in ast.walk(tree):
#         if isinstance(node, ast.FunctionDef):
#             functions.append({
#                 "function": node.name,
#                 "args": [a.arg for a in node.args.args],
#                 "docstring": ast.get_docstring(node)
#             })

#     utils_docs.append({
#         "file": file.name,
#         "functions": functions
#     })

# write_json(OUT, utils_docs)

# print(f"✅ Extracted utils documentation for '{CODEBASE_NAME}'")
