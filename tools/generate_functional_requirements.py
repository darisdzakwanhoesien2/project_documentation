import json
import sys
from pathlib import Path

RAW_CODEBASE = sys.argv[1]

ROOT = Path(__file__).resolve().parents[1]
CODEBASE_NAME = Path(RAW_CODEBASE).name

EX = ROOT / "extracted" / CODEBASE_NAME
DOCS = ROOT / "docs" / CODEBASE_NAME / "product"

PAGES_JSON = EX / "pages.json"
LINKS_JSON = EX / "page_module_links.json"
OUT = DOCS / "functional_requirements.json"

DOCS.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------
# Pages fallback
# -------------------------------------------------
if not PAGES_JSON.exists():
    OUT.write_text(json.dumps({}, indent=2))
    print("⚠️ pages.json missing — empty requirements generated")
    sys.exit(0)

pages = {p["file"]: p for p in json.loads(PAGES_JSON.read_text(encoding="utf-8"))}

links = {}
if LINKS_JSON.exists():
    raw = json.loads(LINKS_JSON.read_text(encoding="utf-8"))
    links = raw.get("links", {})

requirements = {}
counter = 1

for page_file, page in pages.items():
    req_id = f"FR-{counter:03d}"
    link = links.get(page_file, {})

    requirements[req_id] = {
        "feature": page.get("title", page_file),
        "page": page_file,
        "implementation": {
            "architecture": link.get("architecture", "ui-only"),
            "modules": link.get("uses_modules", []),
            "functions": link.get("function_calls", [])
        }
    }
    counter += 1

OUT.write_text(json.dumps(requirements, indent=2), encoding="utf-8")
print(f"✅ Functional requirements generated for '{CODEBASE_NAME}'")
