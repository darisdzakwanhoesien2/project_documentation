import streamlit as st
from utils.storage import load_json, save_json
from utils.execution import execute_trade
from datetime import date

DATA = "data"

brokers = load_json(f"{DATA}/brokers.json")
assets = load_json(f"{DATA}/assets.json")
strategies = load_json(f"{DATA}/strategies.json")
trades = load_json(f"{DATA}/trades.json")

st.set_page_config(layout="wide")
st.title("📈 Multi-Broker Investment Tracker")

# -------------------------
# TRADE ENTRY
# -------------------------
st.header("📝 New Trade")

asset = st.selectbox("Asset", [a["asset_id"] for a in assets])
strategy = st.selectbox("Strategy", [s["strategy_id"] for s in strategies])
broker_id = st.selectbox("Broker", [b["broker_id"] for b in brokers])
action = st.radio("Action", ["BUY", "SELL"])

market_price = st.number_input("Market Price", min_value=0.0)
quantity = st.number_input("Quantity", min_value=1, step=1)
trade_date = st.date_input("Trade Date", date.today())

broker = next(b for b in brokers if b["broker_id"] == broker_id)

if st.button("Execute Trade"):
    exec_result = execute_trade(
        action=action,
        market_price=market_price,
        quantity=quantity,
        broker=broker
    )

    trade = {
        "trade_id": f"T{len(trades)+1:04d}",
        "asset_id": asset,
        "strategy_id": strategy,
        "broker_id": broker_id,
        "action": action,
        "market_price": market_price,
        "quantity": quantity,
        "date": trade_date.isoformat(),
        **exec_result
    }

    trades.append(trade)
    save_json(f"{DATA}/trades.json", trades)

    st.success("Trade recorded")
    st.json(trade)

# -------------------------
# TRADE HISTORY
# -------------------------
st.header("📜 Trade History")
st.dataframe(trades, use_container_width=True)