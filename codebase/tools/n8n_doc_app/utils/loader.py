import json
import streamlit as st
from utils.paths import APP_ROOT
from pathlib import Path


def discover_workflows(workflows_dir: Path):
    """
    Returns:
      {
        "wf_my_workflow_111": {
            "display_name": "My workflow 111",
            "workflow_path": Path,
            "doc_path": Path | None
        }
      }
    """
    workflows = {}

    for wf_file in workflows_dir.glob("*.json"):
        workflow_id = wf_file.stem  # wf_my_workflow_111

        # Try to load name from workflow JSON
        try:
            with open(wf_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                display_name = data.get("name", workflow_id)
        except Exception:
            display_name = workflow_id

        workflows[workflow_id] = {
            "workflow_id": workflow_id,
            "display_name": display_name,
            "workflow_path": wf_file,
            "doc_path": None,
        }

    return workflows

def attach_docs(workflows: dict, docs_dir: Path):
    for doc_file in docs_dir.glob("*.doc.json"):
        workflow_id = doc_file.stem.replace(".doc", "")
        if workflow_id in workflows:
            workflows[workflow_id]["doc_path"] = doc_file
    return workflows


def load_json(relative_path):
    if not relative_path:
        return None

    absolute_path = APP_ROOT / relative_path

    if not absolute_path.exists():
        st.error(f"❌ File not found: {absolute_path}")
        return None

    try:
        content = absolute_path.read_text(encoding="utf-8").strip()
        if not content:
            return None
        return json.loads(content)

    except json.JSONDecodeError as e:
        st.error(f"❌ Invalid JSON: {absolute_path}")
        st.code(str(e))
        return None


# import json
# import os
# import streamlit as st

# def load_json(path):
#     """
#     Safely load JSON.
#     Returns None if file is missing, empty, or invalid.
#     """
#     if not path:
#         return None

#     if not os.path.exists(path):
#         st.warning(f"⚠️ File not found: {path}")
#         return None

#     try:
#         with open(path, "r", encoding="utf-8") as f:
#             content = f.read().strip()

#             if not content:
#                 # Empty file is valid state for documentation
#                 return None

#             return json.loads(content)

#     except json.JSONDecodeError as e:
#         st.error(f"❌ Invalid JSON in {path}")
#         st.code(str(e))
#         return None


# import json

# def load_json(path):
#     if not path:
#         return None
#     with open(path) as f:
#         return json.load(f)