import streamlit as st

def select_user(users):
    return st.selectbox("Select User", list(users["users"].keys()))

def select_asset(assets):
    return st.selectbox("Select Asset", list(assets.keys()))
