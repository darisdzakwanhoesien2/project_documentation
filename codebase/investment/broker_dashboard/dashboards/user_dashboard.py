import streamlit as st
from utils.storage import load_json
from components.controls import select_user
from components.tables import render_dataframe

USERS_PATH = "data/users.json"
PRICES_PATH = "data/market_prices.json"

def render_user_dashboard():
    st.header("👤 User Dashboard")

    users = load_json(USERS_PATH, {})
    prices = load_json(PRICES_PATH, {})

    user = select_user(users)
    u = users["users"][user]

    st.metric("Cash Balance", f"{u['cash']:.2f}")

    rows = []
    for asset, pos in u["exposure"].items():
        mid = (prices[asset]["bid"] + prices[asset]["ask"]) / 2
        unrealized = (mid - pos["entry_price"]) * pos["quantity"]
        savings = (prices[asset]["ask"] - pos["entry_price"]) * pos["quantity"]

        rows.append({
            "Asset": asset,
            "Qty": pos["quantity"],
            "Entry": pos["entry_price"],
            "Mid": mid,
            "Unrealized P&L": unrealized,
            "Saved Spread": savings
        })

    render_dataframe(rows, "Exposure & Savings")
