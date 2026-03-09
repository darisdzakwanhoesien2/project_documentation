import streamlit as st
from utils.storage import load_json, save_json

st.title("📐 Strategy Definition")

strategies = load_json("data/strategies.json")
strategy = strategies[0]

st.subheader(strategy["strategy_id"])

buy_low = st.number_input("Buy Low", value=strategy["buy_rules"]["low"])
buy_high = st.number_input("Buy High", value=strategy["buy_rules"]["high"])
target = st.number_input("Sell Target", value=strategy["sell_rules"]["target"])
stop = st.number_input("Stop Loss", value=strategy["sell_rules"]["stop_loss"])

if st.button("Save Strategy"):
    strategy["buy_rules"]["low"] = buy_low
    strategy["buy_rules"]["high"] = buy_high
    strategy["sell_rules"]["target"] = target
    strategy["sell_rules"]["stop_loss"] = stop
    save_json("data/strategies.json", strategies)
    st.success("Strategy saved")
