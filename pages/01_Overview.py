import streamlit as st
from utils.loader import load_json
from utils.progress import compute_progress

st.title("📊 Documentation Overview")

checklist = load_json("docs_checklist.json")
completed, total, percent = compute_progress(checklist)

st.metric("Completed Documents", f"{completed}/{total}")
st.progress(percent / 100)

st.subheader("📌 Status Breakdown")

for doc, done in checklist.items():
    st.write(f"{'✅' if done else '⬜'} {doc}")