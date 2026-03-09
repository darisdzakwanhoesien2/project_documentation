import streamlit as st

def render_functional(doc):
    flow = doc["functional_flow"]

    st.header("2️⃣ Functional Flow (How It Works)")

    st.subheader("Workflow Logic – Step by Step")
    for i, step in enumerate(flow["conceptual_steps"], 1):
        st.markdown(f"{i}. {step}")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Happy Path")
        st.success(flow["happy_path"])

    with col2:
        st.subheader("Failure Paths")
        for f in flow["failure_paths"]:
            st.error(f)

    st.subheader("Assumptions & Constraints")
    for a in flow["assumptions_and_constraints"]:
        st.markdown(f"- {a}")