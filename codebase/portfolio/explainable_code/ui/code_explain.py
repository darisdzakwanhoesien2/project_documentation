# ui/code_explain.py

import streamlit as st
from utils.code_parser import parse_code_structure


def render_code_explain(file_path: str):
    """
    Render human-readable explanation of a Python script.
    """

    st.subheader("🧠 Code Explainability")

    try:
        explanation = parse_code_structure(file_path)
    except Exception as e:
        st.error(f"Failed to parse code: {e}")
        return

    for block in explanation:
        with st.expander(f"🔹 {block['type']}: {block['name']}"):
            st.markdown(block["description"])
            st.code(block["source"], language="python")
