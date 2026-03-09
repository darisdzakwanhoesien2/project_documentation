import json
import streamlit as st
from pathlib import Path
from datetime import datetime
import pandas as pd
import networkx as nx
import streamlit.components.v1 as components

# -------------------------------------------------
# Page Config
# -------------------------------------------------
st.set_page_config(
    page_title="🧠 Knowledge Graph Viewer",
    layout="wide"
)

st.title("🧠 Knowledge Graph Viewer")
st.caption("Visualize, audit, and debug the generated knowledge graph")

# -------------------------------------------------
# Base Paths
# -------------------------------------------------
BASE = Path("docs/esg_project/esg-birru/improved")
GRAPH_HTML = BASE / "knowledge_graph.html"
NODES_JSON = BASE / "graph_nodes.json"
EDGES_JSON = BASE / "graph_edges.json"
LOG_DIR = BASE / "logs"

# -------------------------------------------------
# Sanity Checks
# -------------------------------------------------
if not GRAPH_HTML.exists():
    st.error("❌ knowledge_graph.html not found. Run build_knowledge_graph.py first.")
    st.stop()

if not NODES_JSON.exists() or not EDGES_JSON.exists():
    st.error("❌ graph_nodes.json or graph_edges.json missing.")
    st.stop()

# -------------------------------------------------
# Load Core Graph Data
# -------------------------------------------------
nodes = json.loads(NODES_JSON.read_text())
edges = json.loads(EDGES_JSON.read_text())

# Build NetworkX graph (for analytics)
G = nx.DiGraph()
for n in nodes:
    G.add_node(n["id"], **n)

for e in edges:
    if e["source"] in G and e["target"] in G:
        G.add_edge(e["source"], e["target"], relation=e["relation"])

# -------------------------------------------------
# Tabs
# -------------------------------------------------
tab_graph, tab_stats, tab_orphans, tab_logs = st.tabs([
    "🌐 Graph",
    "📊 Statistics",
    "🧩 Unconnected Nodes",
    "⚠️ Build Logs"
])

# =================================================
# 🌐 GRAPH TAB
# =================================================
with tab_graph:
    st.subheader("Interactive Knowledge Graph")

    components.html(
        GRAPH_HTML.read_text(encoding="utf-8"),
        height=900,
        scrolling=True
    )

# =================================================
# 📊 STATS TAB
# =================================================
with tab_stats:
    st.subheader("Graph Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Nodes", G.number_of_nodes())
    col2.metric("Total Edges", G.number_of_edges())
    col3.metric("Is Directed", "Yes")
    col4.metric("Connected Components", nx.number_weakly_connected_components(G))

    st.divider()

    # Node types
    type_counts = pd.Series(
        [G.nodes[n].get("type", "unknown") for n in G.nodes]
    ).value_counts()

    st.subheader("Node Types Distribution")
    st.bar_chart(type_counts)

# =================================================
# 🧩 ORPHAN NODES TAB
# =================================================
with tab_orphans:
    st.subheader("Unconnected / Orphan Nodes")

    orphans = [
        n for n in G.nodes
        if G.in_degree(n) == 0 and G.out_degree(n) == 0
    ]

    st.metric("Total Orphan Nodes", len(orphans))

    if not orphans:
        st.success("🎉 No orphan nodes detected.")
    else:
        orphan_data = [
            {
                "node_id": n,
                "type": G.nodes[n].get("type"),
                "details": G.nodes[n]
            }
            for n in orphans
        ]

        df = pd.DataFrame(orphan_data)
        st.dataframe(df, use_container_width=True)

        st.info(
            "ℹ️ Orphan nodes usually indicate:\n"
            "- Missing edges\n"
            "- Deduplication needed\n"
            "- Concept-only documentation nodes\n"
            "- Incomplete extraction"
        )

# =================================================
# ⚠️ LOGS TAB
# =================================================
with tab_logs:
    st.subheader("Build Logs & Warnings")

    if not LOG_DIR.exists():
        st.info("No logs directory found.")
        st.stop()

    logs = sorted(LOG_DIR.glob("build_knowledge_graph_*.json"), reverse=True)

    if not logs:
        st.info("No log files found.")
        st.stop()

    selected_log = st.selectbox(
        "Select log file",
        logs,
        format_func=lambda p: p.name
    )

    log_data = json.loads(selected_log.read_text())

    st.markdown("### Summary")
    st.json(log_data["summary"])

    st.markdown("### Issues")

    issues = log_data.get("issues", [])
    if not issues:
        st.success("No issues recorded in this run.")
    else:
        df_issues = pd.DataFrame(issues)
        st.dataframe(df_issues, use_container_width=True)

        issue_types = pd.Series([i["type"] for i in issues]).value_counts()
        st.bar_chart(issue_types)

        st.info(
            "These issues are expected during early graph construction.\n\n"
            "**Next actions:**\n"
            "- Add missing nodes\n"
            "- Curate edges\n"
            "- Normalize naming conventions\n"
            "- Promote inferred nodes to curated nodes"
        )
