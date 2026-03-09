import streamlit as st
import plotly.graph_objects as go
from utils.pricing import load_price_csv
from utils.indicators import buy_signal, sell_signal
from utils.storage import load_json

st.title("📊 Price Analysis & Signals")

prices = load_price_csv("data/prices/AAPL.csv")
strategy = load_json("data/strategies.json")[0]
trades = load_json("data/trades.json")

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=prices["date"],
    y=prices["close"],
    name="Price"
))

# Buy/Sell Zones
fig.add_hrect(
    y0=strategy["buy_rules"]["low"],
    y1=strategy["buy_rules"]["high"],
    fillcolor="green",
    opacity=0.2,
    line_width=0
)

fig.add_hline(y=strategy["sell_rules"]["target"], line_dash="dash", line_color="red")

# Trades
for t in trades:
    fig.add_scatter(
        x=[t["date"]],
        y=[t["execution_price"]],
        mode="markers",
        marker=dict(color="green" if t["action"]=="BUY" else "red", size=10),
        name=t["action"]
    )

st.plotly_chart(fig, use_container_width=True)

# SIGNALS
latest_price = prices.iloc[-1]["close"]
st.subheader("🚦 Signal Engine")

if buy_signal(latest_price, **strategy["buy_rules"]):
    st.success("BUY SIGNAL")
elif sell_signal(latest_price, **strategy["sell_rules"]):
    st.error("SELL SIGNAL")
else:
    st.info("HOLD")
