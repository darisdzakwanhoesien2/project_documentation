import streamlit as st
from utils.paths import WORKFLOWS_DIR, DOCS_DIR
from utils.loader import discover_workflows, attach_docs, load_json

from renderers.executive import render_executive
from renderers.functional import render_functional
from renderers.technical import render_technical
from renderers.security import render_security
from renderers.operations import render_operations

st.set_page_config(page_title="n8n Workflow Docs", layout="wide")
st.title("📚 n8n Workflow Documentation")

# --------------------------------------------------
# Discover workflows from filesystem
# --------------------------------------------------
workflows = discover_workflows(WORKFLOWS_DIR)
workflows = attach_docs(workflows, DOCS_DIR)

if not workflows:
    st.error("No workflows found in data/workflows/")
    st.stop()

# --------------------------------------------------
# Sidebar selector
# --------------------------------------------------
display_map = {
    wf["display_name"]: wf_id
    for wf_id, wf in workflows.items()
}

selected_name = st.sidebar.selectbox(
    "Select Workflow",
    sorted(display_map.keys())
)

workflow = workflows[display_map[selected_name]]

# --------------------------------------------------
# Load JSON assets
# --------------------------------------------------
raw_workflow = load_json(workflow["workflow_path"])
doc = load_json(workflow["doc_path"]) if workflow["doc_path"] else None

# --------------------------------------------------
# Metadata banner
# --------------------------------------------------
st.caption(
    f"**Workflow ID:** `{workflow['workflow_id']}` | "
    f"Documentation: {'✅ Available' if doc else '❌ Missing'}"
)

# --------------------------------------------------
# Tabs
# --------------------------------------------------
tabs = st.tabs([
    "Executive",
    "Functional",
    "Technical",
    "Security",
    "Operations",
    "Raw Workflow"
])

# --------------------------------------------------
# Render logic
# --------------------------------------------------
if doc:
    with tabs[0]: render_executive(doc)
    with tabs[1]: render_functional(doc)
    with tabs[2]: render_technical(doc)
    with tabs[3]: render_security(doc)
    with tabs[4]: render_operations(doc)
else:
    with tabs[0]:
        st.warning("⚠️ No documentation available for this workflow yet.")

with tabs[5]:
    st.subheader("Raw n8n Workflow JSON")
    st.json(raw_workflow)



# import streamlit as st

# from utils.registry import load_registry
# from utils.loader import load_json

# from renderers.executive import render_executive
# from renderers.functional import render_functional
# from renderers.technical import render_technical
# from renderers.security import render_security
# from renderers.operations import render_operations

# st.set_page_config(
#     page_title="n8n Workflow Documentation Registry",
#     layout="wide"
# )

# st.title("📚 n8n Workflow Documentation Registry")

# # --------------------------------------------------
# # Load registry
# # --------------------------------------------------
# registry = load_registry()

# # --------------------------------------------------
# # Workflow selector
# # --------------------------------------------------
# workflow_map = {
#     wf["display_name"]: wf["workflow_id"]
#     for wf in registry
# }

# selected_name = st.sidebar.selectbox(
#     "Select Workflow",
#     list(workflow_map.keys())
# )

# selected_id = workflow_map[selected_name]
# workflow = next(wf for wf in registry if wf["workflow_id"] == selected_id)

# # --------------------------------------------------
# # Load JSON assets
# # --------------------------------------------------
# raw_workflow = load_json(workflow["raw_workflow_path"])
# doc = load_json(workflow["doc_path"])

# # --------------------------------------------------
# # Metadata banner
# # --------------------------------------------------
# st.caption(
#     f"**Workflow ID:** `{workflow['workflow_id']}`  |  "
#     f"**Status:** {workflow['status']}  |  "
#     f"**Owner:** {workflow.get('owner','unknown')}"
# )

# # --------------------------------------------------
# # Tabs instead of radio (better UX)
# # --------------------------------------------------
# tabs = st.tabs([
#     "Executive",
#     "Functional",
#     "Technical",
#     "Security",
#     "Operations",
#     "Raw Workflow"
# ])

# # --------------------------------------------------
# # Render logic
# # --------------------------------------------------
# if doc:
#     with tabs[0]:
#         render_executive(doc)

#     with tabs[1]:
#         render_functional(doc)

#     with tabs[2]:
#         render_technical(doc)

#     with tabs[3]:
#         render_security(doc)

#     with tabs[4]:
#         render_operations(doc)
# else:
#     st.warning("⚠️ No documentation available for this workflow yet.")

# with tabs[5]:
#     st.subheader("Raw n8n Workflow JSON")
#     st.json(raw_workflow)