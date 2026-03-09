import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

def ensure_dir(path: Path):
    path.mkdir(parents=True, exist_ok=True)

def read_json(path: Path, default=None):
    if not path.exists():
        return default if default is not None else {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def write_json(path: Path, data):
    ensure_dir(path.parent)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
