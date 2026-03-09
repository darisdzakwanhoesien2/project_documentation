import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "data"

def load_json(filename):
    path = BASE / filename
    with open(path, "r") as f:
        return json.load(f)

def save_json(filename, data):
    path = BASE / filename
    with open(path, "w") as f:
        json.dump(data, f, indent=2)