import ast
import json
import sys
from pathlib import Path

RAW_CODEBASE = sys.argv[1]

ROOT = Path(__file__).resolve().parents[1]
CODEBASE_PATH = ROOT / "codebase" / RAW_CODEBASE
CODEBASE_NAME = Path(RAW_CODEBASE).name

PAGES_DIR = CODEBASE_PATH / "pages"
OUT = ROOT / "extracted" / CODEBASE_NAME / "pages.json"

OUT.parent.mkdir(parents=True, exist_ok=True)

if not PAGES_DIR.exists():
    OUT.write_text("[]")
    print("⚠️ No pages/ directory found")
    sys.exit(0)

pages = []

for file in sorted(PAGES_DIR.glob("*.py")):
    try:
        tree = ast.parse(file.read_text(encoding="utf-8"))
    except SyntaxError:
        continue

    title = None
    headers = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and hasattr(node.func, "attr"):
            if node.func.attr in ("title", "header", "subheader"):
                if node.args and isinstance(node.args[0], ast.Constant):
                    headers.append(node.args[0].value)
                    if node.func.attr == "title":
                        title = node.args[0].value

    pages.append({
        "file": file.name,
        "title": title or file.name,
        "headers": headers
    })

OUT.write_text(json.dumps(pages, indent=2), encoding="utf-8")
print(f"✅ Extracted {len(pages)} pages for '{CODEBASE_NAME}'")


# import ast, json, sys
# from pathlib import Path

# BASE = Path("codebase") / sys.argv[1]
# OUT = Path("extracted") / sys.argv[1] / "pages.json"

# pages = []
# for file in (BASE / "pages").glob("*.py"):
#     tree = ast.parse(file.read_text())
#     title = None
#     for node in ast.walk(tree):
#         if isinstance(node, ast.Call) and hasattr(node.func, "attr"):
#             if node.func.attr == "title" and node.args:
#                 title = getattr(node.args[0], "value", None)
#     pages.append({
#         "file": file.name,
#         "title": title or file.name
#     })

# OUT.parent.mkdir(parents=True, exist_ok=True)
# OUT.write_text(json.dumps(pages, indent=2))