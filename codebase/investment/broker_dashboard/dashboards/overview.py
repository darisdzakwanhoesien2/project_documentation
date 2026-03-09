import streamlit as st
from utils.storage import load_json
from utils.validation import validate_system

STATE_PATH = "data/state.json"
USERS_PATH = "data/users.json"
PRICES_PATH = "data/market_prices.json"

def render_overview():
    st.header("🌍 System Overview")

    state = load_json(STATE_PATH, {})
    users = load_json(USERS_PATH, {})
    prices = load_json(PRICES_PATH, {})

    # Totals
    total_user_cash = sum(u["cash"] for u in users["users"].values())
    total_user_exposure_value = 0

    for uname, u in users["users"].items():
        for asset, pos in u["exposure"].items():
            mid = (prices[asset]["bid"] + prices[asset]["ask"]) / 2
            total_user_exposure_value += pos["quantity"] * mid

    custodian_asset_value = 0
    for asset, info in state["custodian"]["assets"].items():
        mid = (prices[asset]["bid"] + prices[asset]["ask"]) / 2
        custodian_asset_value += info["quantity"] * mid

    col1, col2, col3 = st.columns(3)
    col1.metric("Total User Cash", f"{total_user_cash:.2f}")
    col2.metric("User Exposure (MTM)", f"{total_user_exposure_value:.2f}")
    col3.metric("Custodian Asset Value", f"{custodian_asset_value:.2f}")

    # Validation
    warnings = validate_system(state, users)
    if warnings:
        st.warning("⚠️ Accounting Warnings")
        for w in warnings:
            st.write("-", w)
    else:
        st.success("All accounting invariants satisfied")
