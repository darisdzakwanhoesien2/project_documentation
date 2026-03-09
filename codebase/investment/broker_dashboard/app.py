import streamlit as st
import json
from datetime import datetime

# ==========================================
# Initial JSON State
# ==========================================
DEFAULT_STATE = {
    "market": {"ask": 107.0, "bid": 100.0},
    "asset": {"quantity": 1},
    "you": {"cash": 0.0, "has_exposure": True},
    "peer": {"cash": 1000.0, "has_exposure": False, "entry_price": None},
    "booking": None
}

if "state" not in st.session_state:
    st.session_state.state = DEFAULT_STATE

state = st.session_state.state

# ==========================================
# Utilities
# ==========================================
def mid_price():
    return (state["market"]["ask"] + state["market"]["bid"]) / 2

def spread_pct():
    return (state["market"]["ask"] - state["market"]["bid"]) / state["market"]["ask"] * 100

# ==========================================
# UI
# ==========================================
st.set_page_config(layout="wide")
st.title("📊 OTC Peer Booking & Spread Simulation")

st.markdown("""
This dashboard simulates **peer-to-peer economic transfer**
of an asset under **bid–ask spread**, without market execution.
""")

# ==========================================
# Market Controls
# ==========================================
st.subheader("📈 Market Prices")

col1, col2, col3 = st.columns(3)

with col1:
    state["market"]["ask"] = st.number_input(
        "Ask Price", value=state["market"]["ask"], step=0.5
    )

with col2:
    state["market"]["bid"] = st.number_input(
        "Bid Price", value=state["market"]["bid"], step=0.5
    )

with col3:
    st.metric("Spread (%)", f"{spread_pct():.2f}%")

st.divider()

# ==========================================
# Booking Section
# ==========================================
st.subheader("🤝 Peer Booking")

booking_price_type = st.selectbox(
    "Booking Price Reference",
    ["Mid (Fair)", "Ask (Market Buy)", "Bid (Market Sell)"]
)

if booking_price_type == "Mid (Fair)":
    booking_price = mid_price()
elif booking_price_type == "Ask (Market Buy)":
    booking_price = state["market"]["ask"]
else:
    booking_price = state["market"]["bid"]

st.metric("Booking Price", f"{booking_price:.2f}")

if st.button("📥 Book Exposure to Peer"):
    if state["peer"]["has_exposure"]:
        st.warning("Peer already has exposure.")
    else:
        # Cash transfer
        state["peer"]["cash"] -= booking_price
        state["you"]["cash"] += booking_price

        # Exposure transfer
        state["peer"]["has_exposure"] = True
        state["peer"]["entry_price"] = booking_price
        state["you"]["has_exposure"] = False

        # Booking record
        state["booking"] = {
            "price": booking_price,
            "type": booking_price_type,
            "timestamp": datetime.utcnow().isoformat()
        }

        st.success("Exposure booked successfully")

st.divider()

# ==========================================
# Settlement Section
# ==========================================
st.subheader("🏁 Market Exit (Settlement)")

if st.button("📤 Exit on Market (Sell at Bid)"):
    if not state["peer"]["has_exposure"]:
        st.warning("No peer exposure to settle.")
    else:
        exit_price = state["market"]["bid"]

        # Settlement cashflow
        state["you"]["cash"] -= exit_price
        state["peer"]["cash"] += exit_price

        # Reset exposure
        state["peer"]["has_exposure"] = False
        state["peer"]["entry_price"] = None
        state["you"]["has_exposure"] = False

        st.success(f"Settled at {exit_price:.2f}")

st.divider()

# ==========================================
# P&L Section
# ==========================================
st.subheader("💰 P&L Overview")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 👤 You")
    st.metric("Cash", f"{state['you']['cash']:.2f}")
    st.metric("Has Exposure", state["you"]["has_exposure"])

with col2:
    st.markdown("### 🤝 Peer")
    st.metric("Cash", f"{state['peer']['cash']:.2f}")

    if state["peer"]["has_exposure"]:
        unrealized = mid_price() - state["peer"]["entry_price"]
        st.metric("Unrealized P&L", f"{unrealized:.2f}")
    else:
        st.metric("Unrealized P&L", "—")

st.divider()

# ==========================================
# Raw JSON Viewer
# ==========================================
st.subheader("🧾 System State (JSON)")
st.json(state)
