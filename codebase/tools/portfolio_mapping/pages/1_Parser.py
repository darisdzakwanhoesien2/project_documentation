import streamlit as st
from utils.parser import parse_to_json

st.title("📥 Input & Parse")

input_text = st.text_area("Paste your structured text here:", height=400)

if st.button("Parse to JSON"):
    if input_text:
        parsed = parse_to_json(input_text)
        st.session_state["parsed_json"] = parsed
        st.success("Parsing completed!")
    else:
        st.warning("Please paste text first.")