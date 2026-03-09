import pandas as pd
import streamlit as st

def bar_chart(data, x, y, title):
    df = pd.DataFrame(data)
    st.subheader(title)
    st.bar_chart(df.set_index(x)[y])
