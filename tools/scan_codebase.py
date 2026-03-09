import sys
import json
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))

from utils.project_path import parse_project_path


if len(sys.argv) != 2:
    print("Usage: python scan_codebase.py <project>")
    sys.exit(1)

meta = parse_project_path(sys.argv[1])
ROOT = meta["codebase_root"]
OUT_DIR = meta["output_root"]
OUT_DIR.mkdir(parents=True, exist_ok=True)

summary = {
    "project_id": meta["project_id"],
    "cluster": meta["cluster"],
    "total_files": 0,
    "folders": [],
}

for p in ROOT.rglob("*"):
    if p.is_file():
        summary["total_files"] += 1
    elif p.is_dir():
        summary["folders"].append(str(p.relative_to(ROOT)))

with open(OUT_DIR / "summary.json", "w") as f:
    json.dump(summary, f, indent=2)

print(f"✅ Detailed scan completed for '{meta['project_id']}'")


# import sys
# from pathlib import Path
# import json

# CODEBASE = Path("codebases") / sys.argv[1]
# OUT = Path("extracted") / sys.argv[1]

# OUT.mkdir(parents=True, exist_ok=True)

# summary = {
#     "name": sys.argv[1],
#     "has_streamlit": (CODEBASE / "app.py").exists(),
#     "pages": len(list((CODEBASE / "pages").glob("*.py"))),
#     "utils": len(list((CODEBASE / "utils").glob("*.py"))) if (CODEBASE / "utils").exists() else 0
# }

# with open(OUT / "summary.json", "w") as f:
#     json.dump(summary, f, indent=2)

# print(f"✅ Scanned {sys.argv[1]}")