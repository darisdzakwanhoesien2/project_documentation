import streamlit as st
from utils.storage import load_json
from components.tables import render_dataframe

STATE_PATH = "data/state.json"
PRICES_PATH = "data/market_prices.json"

def render_custodian_dashboard():
    st.header("🏦 Custodian Balance Sheet")

    state = load_json(STATE_PATH, {})
    prices = load_json(PRICES_PATH, {})

    st.metric("Custodian Cash", f"{state['custodian']['cash']:.2f}")

    rows = []
    for asset, info in state["custodian"]["assets"].items():
        mid = (prices[asset]["bid"] + prices[asset]["ask"]) / 2
        rows.append({
            "Asset": asset,
            "Quantity": info["quantity"],
            "Avg Cost": info["avg_cost"],
            "Market Value": info["quantity"] * mid
        })

    render_dataframe(rows, "Custodian Assets")
