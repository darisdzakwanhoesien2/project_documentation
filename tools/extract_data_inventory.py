import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODEBASE = sys.argv[1]
BASE = ROOT / "codebase" / CODEBASE
OUT = ROOT / "extracted" / CODEBASE / "data_inventory.json"

data_dirs = ["data", "projects", "old_data"]
inventory = {}

for d in data_dirs:
    folder = BASE / d
    if not folder.exists():
        continue

    for f in folder.rglob("*"):
        if f.is_file():
            entry = {
                "path": str(f.relative_to(BASE)),
                "type": f.suffix.replace(".", ""),
                "sample_keys": []
            }

            if f.suffix == ".json":
                try:
                    data = json.loads(f.read_text(encoding="utf-8"))
                    if isinstance(data, dict):
                        entry["sample_keys"] = list(data.keys())[:15]
                except Exception:
                    pass

            inventory[f.name] = entry

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(inventory, indent=2), encoding="utf-8")

print(f"✅ Data inventory extracted for {CODEBASE}")
