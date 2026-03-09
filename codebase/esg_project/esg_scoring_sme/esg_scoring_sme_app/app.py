# esg_scoring_sme_app/app.py
"""
Streamlit frontend for the SME ESG Scoring App.

Features:
 - Loads questions.json (30 ESG questions)
 - Renders multiclass radio inputs for each question
 - Allows uploading supporting documents (PDF/DOCX/TXT)
 - Calls Hugging Face backend via utils.api_helpers (if available)
 - Falls back to local scoring functions if backend is unavailable
 - Shows breakdown, per-question details, verification & external details
 - Renders visualizations via utils.visualization
"""

import json
import os
from typing import List, Dict, Any, Optional

import streamlit as st
import pandas as pd

# utils (assumes utils folder is a Python package in same dir)
from utils.api_helpers import call_huggingface_inference, local_fallback_scoring, load_config
from utils.scoring import compute_final_esg_score, compute_dimension_scores
from utils.visualization import create_summary_dashboard

# Streamlit page config
st.set_page_config(page_title="🌱 SME ESG Scoring", layout="wide", initial_sidebar_state="expanded")

# ---------- Helper functions ----------
@st.cache_data(ttl=3600)
def load_questions(path: str = "data/questions.json") -> List[Dict[str, Any]]:
    if not os.path.exists(path):
        st.error(f"questions.json not found at {path}. Please add data/questions.json")
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def collect_responses(questions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Render the form and collect responses into a list of dicts:
    {"id": int, "question": str, "response": str, "dimension": str (optional)}
    """
    responses = []
    st.markdown("### Step 1: ESG Self-Assessment (30%)")
    st.caption("Select the option that best describes your company's current status for each question.")

    # For better UX: show questions in two columns
    col1, col2 = st.columns([1, 1])
    half = (len(questions) + 1) // 2
    with col1:
        for q in questions[:half]:
            key = f"q_{q['id']}"
            # Use radio for multi-class; default to middle option if possible
            try:
                default_index = min(1, len(q["options"]) - 1)
                resp = st.radio(q["question"], q["options"], index=default_index, key=key)
            except Exception:
                # fallback simple input
                resp = st.selectbox(q["question"], q["options"], key=key)
            responses.append({"id": q.get("id"), "question": q.get("question"), "response": resp, "dimension": q.get("dimension")})
    with col2:
        for q in questions[half:]:
            key = f"q_{q['id']}"
            try:
                default_index = min(1, len(q["options"]) - 1)
                resp = st.radio(q["question"], q["options"], index=default_index, key=key)
            except Exception:
                resp = st.selectbox(q["question"], q["options"], key=key)
            responses.append({"id": q.get("id"), "question": q.get("question"), "response": resp, "dimension": q.get("dimension")})
    return responses


# ---------- Main app ----------
def main():
    st.title("🌱 SME ESG Compliance — Self Assessment & Verification")
    st.write("Complete the 30-question ESG self-assessment, upload supporting evidence, and run AI-assisted verification.")

    # Load questions
    questions = load_questions("data/questions.json")
    if not questions:
        st.stop()

    # Sidebar: company metadata & config
    st.sidebar.header("Company & Settings")
    company_name = st.sidebar.text_input("Company name (for external search)", value="")
    contact_email = st.sidebar.text_input("Contact email (optional)", value="")
    show_raw_payload = st.sidebar.checkbox("Show payload before sending", value=False)

    st.sidebar.markdown("---")
    st.sidebar.markdown("**Backend config**")
    config = load_config()
    st.sidebar.write(f"HF API: {config.get('api_url', 'Not configured')}")
    # Warning if using default URL
    if "hf_api_url" not in (config or {}) and "HF_API_URL" not in st.secrets:
        st.sidebar.caption("Set HF_API_URL / HF_TOKEN in Streamlit secrets or config.json for production.")

    # Collect responses
    responses = collect_responses(questions)

    st.markdown("---")
    st.markdown("### Step 2: Upload evidence for verification (50%)")
    st.caption("Upload relevant documents that support your claims (PDF, DOCX, TXT). One or multiple files accepted.")
    uploaded_files = st.file_uploader("Upload supporting documents", accept_multiple_files=True, type=["pdf", "docx", "txt"])

    st.markdown("---")
    st.markdown("### Step 3: External sources check (20%)")
    st.caption("External validation will search news/media for mentions about the company (requires a NewsAPI key in secrets).")
    news_api_key = st.secrets.get("NEWS_API_KEY") if hasattr(st, "secrets") else None
    if not news_api_key:
        st.info("No NEWS_API_KEY found in Streamlit secrets — external validation will use a neutral fallback.")

    # Action buttons
    colA, colB = st.columns([1, 1])
    with colA:
        submit_btn = st.button("Submit & Run Full ESG Assessment")
    with colB:
        preview_btn = st.button("Preview Payload")

    # Preview payload if requested
    if preview_btn or show_raw_payload:
        payload_preview = {
            "meta": {"company": company_name, "contact_email": contact_email},
            "responses": responses,
            "num_files": len(uploaded_files)
        }
        st.subheader("Payload preview")
        st.json(payload_preview)

    # Submit flow
    if submit_btn:
        if not company_name:
            st.warning("Please enter the Company name in the sidebar for external validation (recommended).")
        st.info("Preparing payload...")

        payload = {
            "meta": {"company": company_name, "contact_email": contact_email},
            "responses": responses,
            "num_files": len(uploaded_files)
        }

        # Optional: show payload
        if show_raw_payload:
            st.json(payload)

        # First try calling Hugging Face Space backend
        st.info("Sending payload to Hugging Face backend (if configured)...")
        with st.spinner("Contacting backend..."):
            hf_result = call_huggingface_inference(payload, endpoint="predict", files=uploaded_files)

        if hf_result:
            st.success("✅ Received result from backend")
            result = hf_result
            # If backend doesn't include breakdown, also run local compute for richer UI
            try:
                # try to use backend responses; otherwise compute locally for visuals
                if not isinstance(result, dict) or "final_score" not in result:
                    raise ValueError("Backend returned unexpected format")
                # if backend returned detailed components, use them; else compute local to populate UI
                if "components" not in result:
                    # compute local to generate breakdown and visualizations
                    local_computed = compute_final_esg_score(responses, uploaded_files, company=company_name, news_api_key=news_api_key, questions=questions)
                    # merge: prefer backend final_score but use local breakdown if needed
                    local_computed["final_score"] = result.get("final_score", local_computed["final_score"])
                    result = local_computed
            except Exception:
                # fallback: compute everything locally
                result = compute_final_esg_score(responses, uploaded_files, company=company_name, news_api_key=news_api_key, questions=questions)
        else:
            st.warning("⚠️ Backend unavailable — using local scoring fallback.")
            # run full local scoring
            result = compute_final_esg_score(responses, uploaded_files, company=company_name, news_api_key=news_api_key, questions=questions)
            # also annotate mode
            result.setdefault("mode", "local_fallback")

        # Display core metrics
        st.markdown("---")
        st.subheader("Final ESG Score")
        st.metric(label="ESG score (0–100)", value=f"{result['final_score']}/100")

        # Breakdown table
        st.subheader("Score breakdown")
        breakdown_df = result.get("breakdown_df")
        if isinstance(breakdown_df, pd.DataFrame):
            st.dataframe(breakdown_df)
        else:
            st.write(breakdown_df)

        # Show component-level details (verification, external) if available
        comps = result.get("components", {})
        with st.expander("Show verification details (documents)"):
            verify_details = comps.get("verify", {}).get("details")
            if isinstance(verify_details, pd.DataFrame) and not verify_details.empty:
                st.dataframe(verify_details)
            else:
                st.write("No verification details available.")

        with st.expander("Show external validation details (news / social)"):
            external_details = comps.get("external", {}).get("details")
            if isinstance(external_details, pd.DataFrame) and not external_details.empty:
                st.dataframe(external_details)
            else:
                st.write("No external validation details available (or NEWS_API_KEY not provided).")

        # Per-question details from form scoring
        st.subheader("Form responses & per-question scores")
        form_details = comps.get("form", {}).get("details")
        if isinstance(form_details, pd.DataFrame) and not form_details.empty:
            # show important columns
            display_df = form_details.copy()
            # tidy up long question text
            display_df["question"] = display_df["question"].str.slice(0, 120)
            st.dataframe(display_df[["id", "question", "response", "mapped_score", "normalized", "weight", "norm_weight"]])
        else:
            st.write("No form details available.")

        # Visualizations
        st.markdown("---")
        st.subheader("Visualizations")
        # dimension radar
        dim_scores = compute_dimension_scores(responses, questions=questions)
        figs = create_summary_dashboard(dim_scores, breakdown_df if isinstance(breakdown_df, pd.DataFrame) else pd.DataFrame(), form_details if isinstance(form_details, pd.DataFrame) else pd.DataFrame(), external_details if isinstance(external_details, pd.DataFrame) else pd.DataFrame())
        for fig in figs:
            st.pyplot(fig)

        # Option to download results as JSON / CSV
        st.markdown("---")
        st.subheader("Export results")
        if st.button("Download full result JSON"):
            st.download_button("Download JSON", data=json.dumps(result, default=str, indent=2), file_name=f"{company_name or 'company'}_esg_result.json", mime="application/json")
        if isinstance(form_details, pd.DataFrame) and not form_details.empty:
            csv_bytes = form_details.to_csv(index=False).encode("utf-8")
            st.download_button("Download per-question CSV", csv_bytes, file_name=f"{company_name or 'company'}_form_details.csv", mime="text/csv")

        st.success("✅ Assessment complete — you may run again with different inputs.")

    # Footer/help
    st.markdown("---")
    st.info("Notes: \n • Store HF API token under Streamlit secrets as HF_API_URL and HF_TOKEN for production.\n • Provide NEWS_API_KEY in secrets for external validation (NewsAPI).")

if __name__ == "__main__":
    main()
