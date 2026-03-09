import json
from pathlib import Path

def load_json(path):
    if not Path(path).exists():
        return []
    with open(path) as f:
        return json.load(f)

def save_json(path, data):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)