import streamlit as st
import pandas as pd
from utils.storage import load_json

st.title("📦 Portfolio Overview")

trades = load_json("data/trades.json")

if not trades:
    st.info("No trades yet")
else:
    df = pd.DataFrame(trades)
    st.dataframe(df[[
        "asset_id","broker_id","action","quantity","execution_price","net_value"
    ]], use_container_width=True)
