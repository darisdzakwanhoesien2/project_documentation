import streamlit as st
import pandas as pd

def render_executive(doc):
    meta = doc["workflow_metadata"]
    overview = doc["executive_overview"]

    st.header("1️⃣ Executive & Non-Technical Overview")

    st.subheader("Workflow Overview")
    st.markdown(f"""
**Workflow Name:** {meta['name']}  
**Domain:** {meta['assumed_domain']}  

**Purpose:**  
{overview['business_purpose']}

**Trigger:**  
{overview['trigger_description']}
    """)

    st.subheader("Business Value & Impact")
    st.write(overview["high_level_summary"])

    st.markdown("**Primary Outcomes:**")
    for o in overview["primary_outcomes"]:
        st.markdown(f"- {o}")

    st.warning(f"**Failure Impact:** {overview['business_risks_if_fails']}")

    st.subheader("Inputs & Outputs (Non-Technical View)")
    io_df = pd.DataFrame([
        {"Input Source": "Google Sheets (Search Query)", "Output Target": "Google Sheets (Google API)", "Data Type": "Public Search Metadata"}
    ])
    st.dataframe(io_df, use_container_width=True)