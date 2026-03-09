import ast
import json
import sys
from pathlib import Path

# -------------------------------------------------
# Usage:
# python tools/extract_page_module_links.py <codebase>
# -------------------------------------------------

RAW_CODEBASE = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
CODEBASE_NAME = Path(RAW_CODEBASE).name

CODEBASE_DIR = ROOT / "codebase" / CODEBASE_NAME
PAGES_DIR = CODEBASE_DIR / "pages"

EX = ROOT / "extracted" / CODEBASE_NAME
OUT = EX / "page_module_links.json"
OUT.parent.mkdir(parents=True, exist_ok=True)

PAGES_JSON = EX / "pages.json"
MODULES_JSON = EX / "modules.json"

# -------------------------------------------------
# Helpers
# -------------------------------------------------
def normalize_modules(raw):
    normalized = []

    if isinstance(raw, list):
        for item in raw:
            if isinstance(item, dict) and "file" in item:
                normalized.append(item)
            elif isinstance(item, str):
                normalized.append({"file": item, "functions": []})

    elif isinstance(raw, dict):
        for fname, val in raw.items():
            normalized.append({
                "file": fname,
                "functions": val.get("functions", []) if isinstance(val, dict) else []
            })

    return normalized


# -------------------------------------------------
# Guard: pages must exist
# -------------------------------------------------
if not PAGES_JSON.exists():
    OUT.write_text(json.dumps({
        "_status": "no_pages",
        "links": {}
    }, indent=2))
    print("⚠️ pages.json missing — cannot extract links")
    sys.exit(0)

pages = json.loads(PAGES_JSON.read_text(encoding="utf-8"))

# -------------------------------------------------
# If no modules → UI-only
# -------------------------------------------------
if not MODULES_JSON.exists():
    links = {
        p["file"]: {
            "title": p.get("title"),
            "uses_modules": [],
            "function_calls": [],
            "architecture": "ui-only"
        }
        for p in pages
    }

    OUT.write_text(json.dumps({
        "_status": "ui_only",
        "links": links
    }, indent=2))

    print("ℹ️ UI-only system — page_module_links.json generated")
    sys.exit(0)

# -------------------------------------------------
# Load & normalize modules
# -------------------------------------------------
raw_modules = json.loads(MODULES_JSON.read_text(encoding="utf-8"))
modules = normalize_modules(raw_modules)
module_names = {m["file"].replace(".py", "") for m in modules}

# -------------------------------------------------
# AST analysis
# -------------------------------------------------
def analyze_page(path: Path):
    imports, calls = set(), set()

    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except Exception:
        return imports, calls

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for n in node.names:
                imports.add(n.name.split(".")[0])

        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])

        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                calls.add(node.func.id)
            elif isinstance(node.func, ast.Attribute):
                calls.add(node.func.attr)

    return imports, calls

# -------------------------------------------------
# Build links
# -------------------------------------------------
links = {}

for p in pages:
    page_file = p["file"]
    page_path = PAGES_DIR / page_file

    if not page_path.exists():
        continue

    imports, calls = analyze_page(page_path)
    used = sorted(imports.intersection(module_names))

    links[page_file] = {
        "title": p.get("title"),
        "uses_modules": used,
        "function_calls": sorted(calls),
        "architecture": "ui-backend" if used else "ui-only"
    }

OUT.write_text(json.dumps({
    "_status": "ok",
    "links": links
}, indent=2))

print(f"✅ Page → module links extracted for '{CODEBASE_NAME}'")

# import ast
# import json
# import sys
# from pathlib import Path

# # ----------------------------------------
# # Ensure project root is on PYTHONPATH
# # ----------------------------------------
# ROOT = Path(__file__).resolve().parents[1]
# sys.path.insert(0, str(ROOT))

# # ----------------------------------------
# # Usage:
# # python tools/extract_page_module_links.py investment_decision
# # ----------------------------------------

# CODEBASE_NAME = sys.argv[1]

# CODEBASE = ROOT / "codebase" / CODEBASE_NAME
# PAGES_DIR = CODEBASE / "pages"

# EXTRACTED = ROOT / "extracted" / CODEBASE_NAME
# MODULES_JSON = EXTRACTED / "modules.json"
# PAGES_JSON = EXTRACTED / "pages.json"
# OUT = EXTRACTED / "page_module_links.json"

# if not MODULES_JSON.exists():
#     raise FileNotFoundError("modules.json not found. Run extract_modules.py first.")

# if not PAGES_JSON.exists():
#     raise FileNotFoundError("pages.json not found. Run extract_pages.py first.")

# # ----------------------------------------
# # Load extracted metadata
# # ----------------------------------------
# modules = json.loads(MODULES_JSON.read_text(encoding="utf-8"))
# module_names = {m["file"].replace(".py", "") for m in modules}

# pages_meta = json.loads(PAGES_JSON.read_text(encoding="utf-8"))

# # ----------------------------------------
# # Helper: extract imports & function calls
# # ----------------------------------------
# def analyze_page(file_path: Path):
#     tree = ast.parse(file_path.read_text(encoding="utf-8"))

#     imports = set()
#     function_calls = set()

#     for node in ast.walk(tree):
#         # import x
#         if isinstance(node, ast.Import):
#             for n in node.names:
#                 imports.add(n.name.split(".")[0])

#         # from x import y
#         if isinstance(node, ast.ImportFrom) and node.module:
#             imports.add(node.module.split(".")[0])

#         # function calls
#         if isinstance(node, ast.Call):
#             if isinstance(node.func, ast.Name):
#                 function_calls.add(node.func.id)
#             elif isinstance(node.func, ast.Attribute):
#                 function_calls.add(node.func.attr)

#     return imports, function_calls

# # ----------------------------------------
# # Build page → module links
# # ----------------------------------------
# links = {}

# for page in pages_meta:
#     page_file = page["file"]
#     page_path = PAGES_DIR / page_file

#     if not page_path.exists():
#         continue

#     imports, calls = analyze_page(page_path)

#     used_modules = sorted(imports.intersection(module_names))

#     links[page_file] = {
#         "title": page.get("title"),
#         "uses_modules": used_modules,
#         "function_calls": sorted(calls)
#     }

# # ----------------------------------------
# # Save result
# # ----------------------------------------
# OUT.write_text(json.dumps(links, indent=2), encoding="utf-8")

# print(f"✅ Page → Module links extracted for '{CODEBASE_NAME}'")
