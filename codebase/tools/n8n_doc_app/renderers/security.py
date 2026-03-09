import streamlit as st

def render_security(doc):
    sec = doc["security_compliance"]

    st.header("4️⃣ Security, Compliance & Audit")

    st.subheader("Data Classification")
    for d in sec["data_classification"]:
        st.markdown(f"- {d}")

    st.subheader("Credentials Used")
    for c in sec["credentials_used"]:
        st.markdown(f"- {c}")

    st.subheader("Access Control Assumptions")
    st.info(sec["access_control_assumptions"])

    st.subheader("Auditability Notes")
    st.write(sec["auditability_notes"])

    