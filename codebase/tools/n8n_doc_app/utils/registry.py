import json
from utils.paths import REGISTRY_PATH

def load_registry():
    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)["workflows"]

def get_workflow_by_id(registry, workflow_id):
    for wf in registry:
        if wf["workflow_id"] == workflow_id:
            return wf
    return None