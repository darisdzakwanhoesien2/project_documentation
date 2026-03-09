import json
import streamlit as st
import pandas as pd
from pyvis.network import Network
from tempfile import NamedTemporaryFile
from pathlib import Path

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(
    page_title="Neo4j Graph Visualizer (Bulletproof CSV)",
    layout="wide"
)

st.title("🕸️ Neo4j Graph Visualizer")
st.caption("Handles Neo4j Browser CSV with escaped / broken JSON")

# ======================================================
# FILE UPLOAD
# ======================================================
uploaded = st.file_uploader(
    "Upload Neo4j export (CSV / JSONL / TXT)",
    type=["csv", "jsonl", "txt"]
)

if not uploaded:
    st.info("Upload a Neo4j export file to begin.")
    st.stop()

# ======================================================
# LOAD RAW LINES
# ======================================================
raw_lines = []

if uploaded.name.lower().endswith(".csv"):
    df = pd.read_csv(uploaded, header=None)

    st.subheader("🧪 Raw CSV Preview")
    st.write(df.head())
    st.write("Columns:", df.columns.tolist())

    raw_lines = df.iloc[:, 0].dropna().astype(str).tolist()

else:
    raw_lines = uploaded.read().decode("utf-8", errors="ignore").splitlines()

# ======================================================
# JSON RECOVERY (THE REAL FIX)
# ======================================================
def extract_json(cell: str) -> str | None:
    """
    Extract valid JSON object from a broken CSV cell.
    """
    if not isinstance(cell, str):
        return None

    # Remove CSV wrapping
    cell = cell.strip()
    if cell.startswith('"') and cell.endswith('"'):
        cell = cell[1:-1]

    # Unescape doubled quotes
    cell = cell.replace('""', '"')

    # Find JSON boundaries
    start = cell.find("{")
    end = cell.rfind("}")

    if start == -1 or end == -1 or end <= start:
        return None

    return cell[start : end + 1]

# ======================================================
# PARSE GRAPH
# ======================================================
nodes = {}
edges = []
invalid = 0

for line in raw_lines:
    recovered = extract_json(line)

    if not recovered:
        invalid += 1
        continue

    try:
        obj = json.loads(recovered)

        # ---------------- NODE ----------------
        if obj.get("type") == "node":
            node_id = str(obj["id"])
            labels = obj.get("labels", ["Node"])
            props = obj.get("properties", {})

            # Drop huge embeddings
            props.pop("embedding", None)

            nodes[node_id] = {
                "label": labels[0],
                "properties": props
            }

        # ------------- RELATIONSHIP ------------
        elif obj.get("type") == "relationship":
            edges.append({
                "source": str(obj["start"]["id"]),
                "target": str(obj["end"]["id"]),
                "type": obj.get("label", "REL")
            })

    except Exception:
        invalid += 1

# ======================================================
# PARSING SUMMARY
# ======================================================
st.subheader("📊 Parsing Summary")
st.json({
    "total_lines": len(raw_lines),
    "parsed_nodes": len(nodes),
    "parsed_relationships": len(edges),
    "skipped_lines": invalid
})

if not nodes:
    st.error(
        "❌ No nodes parsed.\n\n"
        "The file contains severely mangled CSV-escaped JSON.\n"
        "Even aggressive recovery could not find valid objects."
    )
    st.stop()

st.success(f"Loaded {len(nodes)} nodes and {len(edges)} relationships")

# ======================================================
# SIDEBAR FILTERS
# ======================================================
st.sidebar.header("🔎 Filters")

labels = sorted({n["label"] for n in nodes.values()})
selected_labels = st.sidebar.multiselect(
    "Show node labels",
    labels,
    default=labels
)

search_text = st.sidebar.text_input("Search text in properties")

def visible(props):
    if not search_text:
        return True
    return any(search_text.lower() in str(v).lower() for v in props.values())

# ======================================================
# BUILD GRAPH
# ======================================================
net = Network(
    height="750px",
    width="100%",
    bgcolor="#0e1117",
    font_color="white",
    directed=True
)

label_colors = {
    "Document": "#E74C3C",
    "Chunk": "#3498DB",
    "Entity": "#2ECC71"
}

for node_id, node in nodes.items():
    if node["label"] not in selected_labels:
        continue
    if not visible(node["properties"]):
        continue

    title = "<br>".join(
        f"<b>{k}</b>: {v}"
        for k, v in node["properties"].items()
        if isinstance(v, (str, int, float))
    )

    net.add_node(
        node_id,
        label=node["label"],
        title=title,
        color=label_colors.get(node["label"], "#AAAAAA"),
        size=12
    )

for e in edges:
    if e["source"] in net.node_ids and e["target"] in net.node_ids:
        net.add_edge(e["source"], e["target"], label=e["type"])

# ======================================================
# RENDER
# ======================================================
with NamedTemporaryFile(delete=False, suffix=".html") as f:
    net.save_graph(f.name)

st.components.v1.html(
    Path(f.name).read_text(),
    height=780,
    scrolling=True
)

# ======================================================
# NODE INSPECTOR
# ======================================================
st.subheader("🧾 Node Inspector")
node_id = st.selectbox("Select node ID", sorted(nodes.keys()))
st.json(nodes[node_id])
