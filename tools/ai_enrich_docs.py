import json
import sys
from pathlib import Path

# -------------------------------------------------
# Usage:
# python tools/ai_enrich_docs.py investment/portfolio_tracker
# -------------------------------------------------

RAW_CODEBASE = sys.argv[1]

ROOT = Path(__file__).resolve().parents[1]
CODEBASE_NAME = Path(RAW_CODEBASE).name

EX = ROOT / "extracted" / CODEBASE_NAME
DOCS = ROOT / "docs" / CODEBASE_NAME

OUT = DOCS / "ai_suggestions.json"
OUT.parent.mkdir(parents=True, exist_ok=True)

pages_json = EX / "pages.json"
modules_json = EX / "modules.json"

suggestions = []

# -------------------------------------------------
# Pages
# -------------------------------------------------
if pages_json.exists():
    pages = json.loads(pages_json.read_text(encoding="utf-8"))
    for p in pages:
        suggestions.append({
            "target": p["file"],
            "suggestion": (
                f"Explain the user goal, inputs, and expected outputs "
                f"for page '{p.get('title', p['file'])}'."
            )
        })

# -------------------------------------------------
# Modules
# -------------------------------------------------
if modules_json.exists():
    modules = json.loads(modules_json.read_text(encoding="utf-8"))
    for m in modules:
        suggestions.append({
            "target": m["file"],
            "suggestion": (
                "Add business rules, assumptions, and edge cases "
                "handled by this module."
            )
        })

# -------------------------------------------------
# Save (even if empty)
# -------------------------------------------------
OUT.write_text(json.dumps(suggestions, indent=2), encoding="utf-8")

print(f"✅ AI documentation suggestions generated for '{CODEBASE_NAME}'")
