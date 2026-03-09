import json
import sys
from pathlib import Path

# -------------------------------------------------
# Usage:
# python tools/generate_markdown_docs.py investment/portfolio_tracker
# -------------------------------------------------

RAW_CODEBASE = sys.argv[1]

ROOT = Path(__file__).resolve().parents[1]
CODEBASE_NAME = Path(RAW_CODEBASE).name

EX = ROOT / "extracted" / CODEBASE_NAME
DOCS = ROOT / "docs" / CODEBASE_NAME

DOCS.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------
# Helpers
# -------------------------------------------------
def write_md(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def normalize_list_or_dict(raw, file_key="file"):
    """
    Normalizes:
    - list[dict]
    - dict[file -> dict]
    - list[str]
    Into:
    [
      { "file": "...", ... }
    ]
    """
    out = []

    if isinstance(raw, list):
        for item in raw:
            if isinstance(item, dict) and file_key in item:
                out.append(item)
            elif isinstance(item, str):
                out.append({file_key: item})
    elif isinstance(raw, dict):
        for k, v in raw.items():
            if isinstance(v, dict):
                v = dict(v)
                v[file_key] = k
                out.append(v)
            elif isinstance(v, list):
                out.append({file_key: k, "functions": v})
    return out


# -------------------------------------------------
# Frontend Pages
# -------------------------------------------------
pages_json = EX / "pages.json"

if pages_json.exists():
    pages_raw = json.loads(pages_json.read_text(encoding="utf-8"))
    pages = normalize_list_or_dict(pages_raw)

    for p in pages:
        write_md(
            DOCS / "frontend/pages" / f"{p['file']}.md",
            f"# {p.get('title', p['file'])}\n\n"
            "## Sections\n\n"
            + "\n".join(f"- {h}" for h in p.get("headers", []))
        )
else:
    write_md(
        DOCS / "frontend/pages/README.md",
        "# Frontend Pages\n\nNo Streamlit pages detected."
    )

# -------------------------------------------------
# Backend Modules
# -------------------------------------------------
modules_json = EX / "modules.json"

if modules_json.exists():
    modules_raw = json.loads(modules_json.read_text(encoding="utf-8"))
    modules = normalize_list_or_dict(modules_raw)

    for m in modules:
        content = f"# {m['file']}\n\n"
        for fn in m.get("functions", []):
            content += f"## {fn.get('function')}("
            content += ", ".join(fn.get("args", []))
            content += ")\n\n"
            if fn.get("docstring"):
                content += f"{fn['docstring']}\n\n"

        write_md(
            DOCS / "backend/modules" / f"{m['file']}.md",
            content
        )
else:
    write_md(
        DOCS / "backend/modules/README.md",
        "# Backend Modules\n\nNo backend modules detected."
    )

# -------------------------------------------------
# Utils (FULLY NORMALIZED — THIS IS YOUR FIX)
# -------------------------------------------------
utils_json = EX / "utils.json"

def normalize_utils(raw):
    """
    Guarantees:
    [
      { "file": "...", "functions": [...] }
    ]
    """
    normalized = []

    if isinstance(raw, list):
        for item in raw:
            if isinstance(item, dict) and "file" in item:
                normalized.append(item)
            elif isinstance(item, str):
                normalized.append({"file": item, "functions": []})

    elif isinstance(raw, dict):
        for fname, val in raw.items():
            if isinstance(val, dict):
                normalized.append({
                    "file": fname,
                    "functions": val.get("functions", [])
                })
            elif isinstance(val, list):
                normalized.append({
                    "file": fname,
                    "functions": val
                })

    return normalized


if utils_json.exists():
    raw_utils = json.loads(utils_json.read_text(encoding="utf-8"))
    utils = normalize_utils(raw_utils)

    for u in utils:
        content = f"# {u['file']}\n\n"

        for fn in u.get("functions", []):
            content += f"## {fn.get('function', 'unknown')}("
            content += ", ".join(fn.get("args", []))
            content += ")\n\n"

            if fn.get("docstring"):
                content += f"{fn['docstring']}\n\n"

        write_md(
            DOCS / "backend/utils" / f"{u['file']}.md",
            content
        )

# -------------------------------------------------
# Data Inventory
# -------------------------------------------------
data_json = EX / "data_inventory.json"

if data_json.exists():
    data = json.loads(data_json.read_text(encoding="utf-8"))
    write_md(
        DOCS / "data/data_inventory.md",
        "# Data Inventory\n\n"
        + "\n".join(
            f"- **{k}** ({v.get('type', 'unknown')}) → `{v.get('path')}`"
            for k, v in data.items()
        )
    )

print(f"✅ Markdown documentation generated for '{CODEBASE_NAME}'")
