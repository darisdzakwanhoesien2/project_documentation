import streamlit as st

def render_operations(doc):
    ops = doc["operations"]

    st.header("5️⃣ Operations & Runbook")

    st.subheader("Monitoring & Alerting")
    st.write(ops["monitoring_and_alerting"])

    st.subheader("Manual Run Procedure")
    st.code(ops["manual_run_procedure"])

    st.subheader("Recovery Procedure")
    st.warning(ops["recovery_procedure"])

    st.subheader("Known Issues")
    for issue in ops["known_issues"]:
        st.markdown(f"- {issue}")

    st.subheader("SLA Expectations")
    st.write(ops["sla_expectations"])