import streamlit as st
from utils.loader import load_json, save_json
from utils.progress import compute_progress

st.title("☑️ Documentation Checklist")

checklist = load_json("docs_checklist.json")

updated = {}
for doc, done in checklist.items():
    updated[doc] = st.checkbox(doc, value=done)

completed, total, percent = compute_progress(updated)

st.divider()
st.metric("Progress", f"{percent}%")
st.progress(percent / 100)

if st.button("💾 Save Checklist"):
    save_json("docs_checklist.json", updated)
    st.success("Checklist saved!")