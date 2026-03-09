import networkx as nx
import pandas as pd
import streamlit as st

@st.cache_data
def load_graph(edges_path, nodes_path=None):
    edges = pd.read_csv(edges_path)
    G = nx.from_pandas_edgelist(edges, source="source", target="target")

    if nodes_path:
        nodes = pd.read_csv(nodes_path)
        for _, row in nodes.iterrows():
            G.nodes[row["id"]].update(row.to_dict())

    return G