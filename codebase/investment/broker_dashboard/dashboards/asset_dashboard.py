import streamlit as st
from utils.storage import load_json
from components.controls import select_asset

STATE_PATH = "data/state.json"
USERS_PATH = "data/users.json"
PRICES_PATH = "data/market_prices.json"

def render_asset_dashboard():
    st.header("📦 Asset Analytics")

    state = load_json(STATE_PATH, {})
    users = load_json(USERS_PATH, {})
    prices = load_json(PRICES_PATH, {})

    asset = select_asset(state["custodian"]["assets"])

    cust_qty = state["custodian"]["assets"][asset]["quantity"]
    user_qty = sum(
        u["exposure"].get(asset, {}).get("quantity", 0)
        for u in users["users"].values()
    )

    spread = prices[asset]["ask"] - prices[asset]["bid"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Custodian Quantity", cust_qty)
    col2.metric("User Exposure", user_qty)
    col3.metric("Spread", f"{spread:.2f}")

    if user_qty > cust_qty:
        st.error("Exposure exceeds custody — system risk!")
    else:
        st.success("Asset coverage OK")
