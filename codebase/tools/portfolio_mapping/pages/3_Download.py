import streamlit as st
import json

st.title("⬇ Download JSON")

if "parsed_json" in st.session_state:
    json_str = json.dumps(st.session_state["parsed_json"], indent=2)

    st.download_button(
        label="Download JSON",
        data=json_str,
        file_name="cv_dataset.json",
        mime="application/json"
    )
else:
    st.info("No parsed data available.")