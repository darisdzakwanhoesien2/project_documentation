import streamlit as st
from services.graph_loader import load_graph
from components.graph_plot import plot_graph

st.header("🕸 Graph Visualization")

G = load_graph("data/raw/edges.csv")

fig = plot_graph(G)
st.pyplot(fig)