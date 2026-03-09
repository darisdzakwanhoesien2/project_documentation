import streamlit as st
import pandas as pd
from utils.loader import load_json, save_json

st.title("📋 Documentation Master Table")

data = load_json("docs_master.json")
df = pd.DataFrame(data)

edited = st.data_editor(
    df,
    num_rows="dynamic",
    use_container_width=True
)

if st.button("💾 Save Changes"):
    save_json("docs_master.json", edited.to_dict(orient="records"))
    st.success("Saved successfully!")