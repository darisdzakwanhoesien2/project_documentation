import streamlit as st
import pandas as pd
from utils.storage import load_json
from utils.metrics import compute_pnl, cost_leakage

st.title("📉 Performance & Cost Leakage")

trades = load_json("data/trades.json")

if not trades:
    st.info("No trades to analyze")
    st.stop()

pnl = compute_pnl(trades)
leak = cost_leakage(trades)

st.subheader("🧮 P/L per Broker")
st.dataframe(pnl, use_container_width=True)

st.subheader("📉 Cost Leakage")
st.dataframe(leak, use_container_width=True)
