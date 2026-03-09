import streamlit as st
import json
import pandas as pd

from utils.parser import parse_workflow
from utils.documenter import summarize_node
from utils.graph import build_graph

st.set_page_config(page_title="n8n Workflow Documenter", layout="wide")
st.title("📘 n8n Workflow Documentation Generator")

uploaded_files = st.file_uploader(
    "Upload one or more n8n workflow JSON files",
    type=["json"],
    accept_multiple_files=True,
)

if not uploaded_files:
    st.info("Upload n8n workflow JSON files to generate documentation.")
else:
    for file in uploaded_files:
        data = json.load(file)
        wf = parse_workflow(data)

        st.divider()
        st.header(f"🧩 Workflow: {wf['name']}")

        col1, col2, col3 = st.columns(3)
        col1.metric("Nodes", len(wf["nodes"]))
        col2.metric("Active", wf["active"])
        col3.metric("Execution Order", wf["settings"].get("executionOrder", "unknown"))

        # ======================
        # Node Documentation
        # ======================
        st.subheader("📌 Node Documentation")

        node_docs = [summarize_node(n) for n in wf["nodes"]]
        df = pd.DataFrame(node_docs)[["name", "type", "credentials"]]
        st.dataframe(df, use_container_width=True)

        # ======================
        # Detailed Node View
        # ======================
        st.subheader("🔍 Node Details")

        for node in node_docs:
            with st.expander(node["name"]):
                st.write(f"**Type:** `{node['type']}`")
                st.write(f"**Credentials:** {node['credentials'] or 'None'}")

                if node["parameters"]:
                    st.write("**Parameters:**")
                    st.json(node["parameters"])

                if node["code"]:
                    st.write("**Code:**")
                    st.code(node["code"], language="javascript")

        # ======================
        # Execution Flow
        # ======================
        st.subheader("🔗 Execution Flow")

        G = build_graph(wf["connections"])
        edges = [{"from": u, "to": v} for u, v in G.edges()]
        st.json(edges)