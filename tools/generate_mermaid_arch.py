import json
import sys
from pathlib import Path

# -------------------------------------------------
# Usage:
# python tools/generate_mermaid_arch.py <codebase>
# -------------------------------------------------

RAW_CODEBASE = sys.argv[1]
ROOT = Path(__file__).resolve().parents[1]
CODEBASE_NAME = Path(RAW_CODEBASE).name

EX = ROOT / "extracted" / CODEBASE_NAME
DOCS = ROOT / "docs" / CODEBASE_NAME / "architecture"
OUT = DOCS / "architecture.mmd"

DOCS.mkdir(parents=True, exist_ok=True)

PAGES_JSON = EX / "pages.json"
MODULES_JSON = EX / "modules.json"
LINKS_JSON = EX / "page_module_links.json"

# -------------------------------------------------
# Helpers
# -------------------------------------------------
def normalize_modules(raw):
    out = []

    if isinstance(raw, list):
        for item in raw:
            if isinstance(item, dict) and "file" in item:
                out.append(item)
            elif isinstance(item, str):
                out.append({"file": item})

    elif isinstance(raw, dict):
        for fname in raw.keys():
            out.append({"file": fname})

    return out


lines = ["graph TD"]

# -------------------------------------------------
# Pages
# -------------------------------------------------
if PAGES_JSON.exists():
    pages = json.loads(PAGES_JSON.read_text(encoding="utf-8"))
    for p in pages:
        pid = f'UI_{p["file"].replace(".", "_")}'
        label = p.get("title", p["file"])
        lines.append(f'{pid}["{label}"]')

# -------------------------------------------------
# Modules
# -------------------------------------------------
modules = []
if MODULES_JSON.exists():
    raw_modules = json.loads(MODULES_JSON.read_text(encoding="utf-8"))
    modules = normalize_modules(raw_modules)

    for m in modules:
        mid = f'MOD_{m["file"].replace(".", "_")}'
        lines.append(f'{mid}["{m["file"]}"]')

# -------------------------------------------------
# Links
# -------------------------------------------------
if LINKS_JSON.exists():
    raw = json.loads(LINKS_JSON.read_text(encoding="utf-8"))
    links = raw.get("links", {})

    for page, info in links.items():
        pnode = f'UI_{page.replace(".", "_")}'
        for mod in info.get("uses_modules", []):
            mnode = f'MOD_{mod}_py'
            lines.append(f"{pnode} --> {mnode}")

# -------------------------------------------------
# Fallback
# -------------------------------------------------
if len(lines) == 1:
    lines.append('SYSTEM["Streamlit Application"]')

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"✅ Mermaid architecture diagram generated for '{CODEBASE_NAME}'")
