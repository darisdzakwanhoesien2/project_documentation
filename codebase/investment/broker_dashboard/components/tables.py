import pandas as pd
import streamlit as st

def render_dataframe(data, title=None):
    if title:
        st.subheader(title)
    if not data:
        st.info("No data")
        return
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)
