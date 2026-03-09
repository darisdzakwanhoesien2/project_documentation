import streamlit as st
from loaders.model_loader import load_model
from loaders.data_loader import load_data
from ui.overview import render_overview
from ui.global_explain import render_global
from ui.local_explain import render_local
from ui.code_explain import render_code_explain

st.set_page_config(page_title="Model Explainability Dashboard", layout="wide")

st.title("🧠 Model Explainability Dashboard")

model = load_model()
data = load_data()

tabs = st.tabs([
    "🔍 Pipeline Overview",
    "📊 Global Explainability",
    "🧑 Prediction Explanation",
    "🧠 Code Explainability"
])

with tabs[0]:
    render_overview(model, data)

with tabs[1]:
    render_global(model, data)

with tabs[2]:
    render_local(model, data)

with tabs[3]:
    render_code_explain("mercor_cheating_detection_lgb_xgb_cat.py")