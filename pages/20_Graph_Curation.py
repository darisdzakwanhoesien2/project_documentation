import streamlit as st
import json
from pathlib import Path
import pandas as pd

st.set_page_config(layout="wide", page_title="🧠 Graph Curation")

st.title("🧠 Knowledge Graph Curation Layer")
st.caption("Review, deduplicate, and manually curate nodes & edges before graph construction")

# -------------------------------------------------
# Paths
# -------------------------------------------------
BASE = Path("docs/esg_project/esg-birru/improved")

NODES_PATH = BASE / "graph_nodes.json"
EDGES_PATH = BASE / "graph_edges.json"

CURATED_NODES = BASE / "graph_nodes_curated.json"
CURATED_EDGES = BASE / "graph_edges_curated.json"

# -------------------------------------------------
# Load data safely
# -------------------------------------------------
def load_json(path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text())
    except Exception as e:
        st.error(f"Failed to load {path.name}: {e}")
        return default


nodes = load_json(NODES_PATH, [])
edges = load_json(EDGES_PATH, [])

if not nodes:
    st.warning("No nodes found. Run improve_json.py first.")
    st.stop()

# -------------------------------------------------
# Sidebar filters
# -------------------------------------------------
st.sidebar.header("🔎 Filters")

node_types = sorted({n["type"] for n in nodes})
selected_types = st.sidebar.multiselect(
    "Node types",
    node_types,
    default=node_types
)

filtered_nodes = [n for n in nodes if n["type"] in selected_types]

# -------------------------------------------------
# NODE TABLE
# -------------------------------------------------
st.header("📦 Nodes")

node_df = pd.DataFrame(filtered_nodes)

st.dataframe(
    node_df,
    use_container_width=True,
    hide_index=True
)

# -------------------------------------------------
# Duplicate detection
# -------------------------------------------------
st.subheader("⚠️ Duplicate Node Detection")

dup_ids = node_df["id"].value_counts()
dup_ids = dup_ids[dup_ids > 1]

if dup_ids.empty:
    st.success("No duplicate node IDs detected.")
else:
    st.error("Duplicate node IDs found:")
    st.write(dup_ids)

# -------------------------------------------------
# Node editor
# -------------------------------------------------
st.subheader("✏️ Edit Node")

node_ids = [n["id"] for n in nodes]
selected_node_id = st.selectbox("Select node to edit", node_ids)

node = next(n for n in nodes if n["id"] == selected_node_id)

with st.form("edit_node"):
    new_id = st.text_input("Node ID", node["id"])
    new_type = st.text_input("Node Type", node["type"])

    extra_fields = {
        k: v for k, v in node.items()
        if k not in {"id", "type"}
    }

    updated_fields = {}
    for k, v in extra_fields.items():
        updated_fields[k] = st.text_input(k, str(v))

    submitted = st.form_submit_button("💾 Update Node")

    if submitted:
        node["id"] = new_id
        node["type"] = new_type
        for k, v in updated_fields.items():
            node[k] = v
        st.success("Node updated (in-memory). Remember to save.")

# -------------------------------------------------
# EDGE TABLE
# -------------------------------------------------
st.header("🔗 Edges")

edge_df = pd.DataFrame(edges)
st.dataframe(edge_df, use_container_width=True, hide_index=True)

# -------------------------------------------------
# Edge deletion
# -------------------------------------------------
st.subheader("🗑 Delete Edge")

edge_idx = st.number_input(
    "Edge index",
    min_value=0,
    max_value=max(0, len(edges) - 1),
    step=1
)

if st.button("Delete selected edge"):
    removed = edges.pop(edge_idx)
    st.warning(f"Removed edge: {removed}")

# -------------------------------------------------
# Add edge
# -------------------------------------------------
st.subheader("➕ Add Edge")

with st.form("add_edge"):
    src = st.selectbox("Source node", node_ids, key="src")
    dst = st.selectbox("Target node", node_ids, key="dst")
    rel = st.text_input("Relation", value="RELATED_TO")

    add = st.form_submit_button("Add Edge")

    if add:
        edges.append({
            "source": src,
            "target": dst,
            "relation": rel
        })
        st.success("Edge added.")

# -------------------------------------------------
# Save curated graph
# -------------------------------------------------
st.divider()
st.header("💾 Save Curated Graph")

if st.button("Save curated nodes & edges"):
    CURATED_NODES.write_text(json.dumps(nodes, indent=2))
    CURATED_EDGES.write_text(json.dumps(edges, indent=2))
    st.success("Saved curated graph JSONs.")

st.caption("Next step: build_knowledge_graph.py should read *_curated.json if present.")