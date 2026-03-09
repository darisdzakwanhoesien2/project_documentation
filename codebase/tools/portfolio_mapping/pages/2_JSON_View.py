import streamlit as st
import json

st.title("🗂 JSON Viewer")

if "parsed_json" in st.session_state:
    st.json(st.session_state["parsed_json"])
else:
    st.info("No parsed data available. Go to Parser page first.")