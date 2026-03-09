import streamlit as st
import pandas as pd

def render_technical(doc):
    tech = doc["technical_details"]

    st.header("3️⃣ Technical Details")

    st.subheader("Trigger Definition")
    st.json(tech["trigger"])

    st.subheader("Node-by-Node Breakdown")

    for node in tech["nodes"]:
        with st.expander(node["node_name"]):
            st.markdown(f"""
**Type:** `{node['node_type']}`  
**Purpose:** {node['purpose']}
            """)

            if node["key_parameters"]:
                st.markdown("**Key Parameters:**")
                st.json(node["key_parameters"])

            st.markdown(f"**Inputs:** {node['inputs']}")
            st.markdown(f"**Outputs:** {node['outputs']}")

    st.subheader("Data Schema Overview")
    schema_df = pd.DataFrame(
        [{"Field": f} for f in tech["data_schema_overview"]]
    )
    st.dataframe(schema_df, use_container_width=True)

    st.subheader("Environment Variables")
    st.markdown(", ".join(tech["environment_variables"]))