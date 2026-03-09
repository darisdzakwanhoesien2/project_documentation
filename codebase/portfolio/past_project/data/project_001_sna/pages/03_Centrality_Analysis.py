import streamlit as st
import pandas as pd
from services.graph_loader import load_graph
from services.metrics_service import compute_centrality

st.header("📐 Centrality Analysis")

G = load_graph(
    "data/raw/edges.csv",
    "data/raw/nodes.csv"
)

metrics = compute_centrality(G)

df = pd.DataFrame(metrics)
df["node"] = df.index

st.dataframe(df.sort_values("degree", ascending=False))

st.bar_chart(df.set_index("node")[["degree", "betweenness"]])