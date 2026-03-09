import streamlit as st
import pandas as pd
from utils.storage import load_json

st.title("📝 Trade Journal")

trades = load_json("data/trades.json")

if trades:
    st.dataframe(pd.DataFrame(trades), use_container_width=True)
else:
    st.info("No trades recorded")
