from pathlib import Path

# This resolves to: n8n_doc_app/
APP_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = APP_ROOT / "data"
DOCS_DIR = DATA_DIR / "docs"
WORKFLOWS_DIR = DATA_DIR / "workflows"
REGISTRY_PATH = DATA_DIR / "registry.json"
