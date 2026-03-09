import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CB = sys.argv[1]

EX = ROOT / "extracted" / CB
DOCS = ROOT / "docs" / CB

score = {
    "pages": len(list((DOCS / "frontend/pages").glob("*.md"))),
    "modules": len(list((DOCS / "backend/modules").glob("*.md"))),
    "data": (DOCS / "data/data_inventory.md").exists()
}

total = 1 + len(list((EX / "pages.json").read_text())) if (EX / "pages.json").exists() else 1

result = {
    "score": score,
    "overall_percent": int((sum(bool(v) for v in score.values()) / 3) * 100)
}

(EX / "doc_score.json").write_text(json.dumps(result, indent=2))
print(f"✅ Documentation score computed for {CB}")
