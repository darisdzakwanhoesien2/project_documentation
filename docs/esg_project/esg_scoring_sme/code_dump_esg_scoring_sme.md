# 📦 Full Code Dump — `esg_project/esg_scoring_sme`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
🌱 ESG_App_Project/
├── README.md
│
├── 📂 esg_scoring_sme/    # 💻 Hugging Face Space backend (model inference API)
│   ├── app.py             # FastAPI/Gradio backend (serves /predict endpoint)
│   ├── requirements.txt                # Hugging Face dependencies
│   └── README.md              # Hugging Face Space README (shown on Space page)
│
├── 📂 esg_scoring_sme_app/    # 🧠 Streamlit frontend app (main app for SMEs)
│   ├── app.py                          # Streamlit entry point
│   ├── requirements.txt                # Streamlit dependencies
│   ├── 📂 data/
│   │   ├── questions.json              # 30 ESG questions
│   │   └── responses.db                # (Optional) store responses
│   ├── 📂 models/                      # Local fallback models (optional)
│   │   ├── esg_classifier.pt
│   │   └── fact_checker.pt
│   ├── 📂 utils/                       # Shared helper scripts
│   │   ├── scoring.py
│   │   ├── verify.py
│   │   ├── external_validation.py
│   │   ├── visualization.py
│   │   └── api_helpers.py              # Connects to Hugging Face API
│   ├── config.json                     # Settings (HF endpoint, API key, etc.)
│   └── README.md
│
└── .gitignore
```

## 📁 `esg_scoring_new/README.md`

```markdown
esg_compliance_app/
│
├── app.py                        # Main Streamlit app
├── data/
│   └── questions.json             # ESG question bank + scoring metadata
│
├── modules/
│   ├── __init__.py
│   ├── scoring.py        # Scoring logic (form weight + upload adjustment)
│   └── utils.py          # Helper functions (file saving, validation)
│
├── uploads/                       # Folder to store uploaded supporting documents
│
├── requirements.txt
└── README.md
# esg_scoring
```

## 📁 `esg_scoring_new/app.py`

```python
import streamlit as st
import json
from modules.scoring import compute_score
from modules.utils import save_uploaded_file

st.set_page_config(page_title="ESG Compliance App", layout="centered")

st.title("🌱 ESG Compliance Evaluation")
st.markdown("Evaluate your organization's ESG compliance using structured questions.")

# Load question data
with open("data/questions.json", "r") as f:
    questions = json.load(f)

responses = []

# Iterate through ESG dimensions
for dimension, q_list in questions.items():
    st.subheader(f"📘 {dimension} Dimension")

    for q in q_list:
        st.write(f"**{q['question']}**")
        answer = st.radio(f"Select answer for {q['id']}", ["Yes", "No"], key=q['id'])
        uploaded = False

        if answer == "Yes":
            upload = st.file_uploader("Upload supporting document (optional)", key=f"{q['id']}_upload")
            if upload:
                save_uploaded_file(upload, q['id'])
                uploaded = True

        responses.append({
            "id": q["id"],
            "answer": answer,
            "uploaded": uploaded,
            "weight": q["weight"]
        })

st.markdown("---")

if st.button("Compute ESG Compliance Score"):
    final_score = compute_score(responses)
    st.success(f"✅ Your ESG Compliance Score: **{final_score}/100**")

    if final_score >= 80:
        st.balloons()
        st.info("Excellent ESG compliance! 🌿")
    elif final_score >= 50:
        st.warning("Moderate compliance. Some areas need improvement.")
    else:
        st.error("Low compliance. Immediate ESG improvements recommended.")
```

## 📁 `esg_scoring_new/modules/scoring.py`

```python
import pandas as pd

def compute_score(responses):
    """
    responses: list of dicts -> [{'id': 'E1', 'answer': 'Yes', 'uploaded': True, 'weight': 0.15}, ...]
    """
    total_weight = sum(r['weight'] for r in responses)
    score = 0

    for r in responses:
        base = 0
        if r['answer'] == "Yes":
            if r['uploaded']:
                base = 1.0    # Full score
            else:
                base = 0.7    # Partial score if no supporting doc
        else:
            base = 0.0        # Lowest score if answered No

        score += base * r['weight']

    normalized_score = (score / total_weight) * 100  # out of 100
    return round(normalized_score, 2)
```

## 📁 `esg_scoring_new/modules/utils.py`

```python
import os

UPLOAD_DIR = "uploads"

def save_uploaded_file(uploaded_file, question_id):
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(UPLOAD_DIR, f"{question_id}_{uploaded_file.name}")
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return file_path
```

## 📁 `esg_scoring_new/requirements.txt`

```
streamlit
pandas
numpy
```

## 📁 `esg_scoring_sme/README.md`

```markdown
---
title: Esg Scoring Sme
emoji: 🌖
colorFrom: indigo
colorTo: purple
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
pinned: false
---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
```

## 📁 `esg_scoring_sme/app.py`

```python
import gradio as gr
from transformers import pipeline

# Load your model
model = pipeline("text-classification", model="ProsusAI/finbert")

# Define prediction function
def predict(text):
    results = model(text)
    return results

# Gradio interface
iface = gr.Interface(
    fn=predict,
    inputs=gr.Textbox(label="Input text"),
    outputs="json",
    title="ESG Sentiment Model",
    description="Predict sentiment for ESG-related company text."
)

if __name__ == "__main__":
    iface.launch()
```

## 📁 `esg_scoring_sme/requirements.txt`

```
transformers
torch
gradio
```

## 📁 `esg_scoring_sme_app/app.py`

```python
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
```

## 📁 `esg_scoring_sme_app/config.json`

```json

```

## 📁 `esg_scoring_sme_app/requirements.txt`

```
PyPDF2
```

## 📁 `esg_scoring_sme_app/utils/api_helpers.py`

```python
"""
utils/api_helpers.py

Handles communication between the Streamlit frontend (esg_scoring_sme_app)
and the Hugging Face Space backend (esg_scoring_sme).

Features:
 - Config management (API URL, token)
 - POST/GET request wrappers
 - Safe retry and error handling
 - File upload support (optional)
 - Local fallback for offline mode

Requires:
 - requests
 - streamlit (optional for logging in UI)
"""

import os
import json
import requests
from typing import Any, Dict, Optional, Union, List
from requests.adapters import HTTPAdapter, Retry

try:
    import streamlit as st
    HAS_STREAMLIT = True
except ImportError:
    HAS_STREAMLIT = False


# ------------------------------------------------------------
# 1️⃣ Load Configuration
# ------------------------------------------------------------
def load_config(config_path: str = None) -> Dict[str, str]:
    """
    Load Hugging Face API configuration from:
     - Streamlit secrets (preferred)
     - config.json file (fallback)
     - Environment variables (final fallback)
    """
    config = {}

    # Try Streamlit secrets
    if HAS_STREAMLIT and hasattr(st, "secrets"):
        if "HF_API_URL" in st.secrets:
            config["api_url"] = st.secrets["HF_API_URL"]
        if "HF_TOKEN" in st.secrets:
            config["api_token"] = st.secrets["HF_TOKEN"]

    # Try config.json file
    if not config_path:
        base = os.path.dirname(os.path.dirname(__file__))
        config_path = os.path.join(base, "config.json")

    if os.path.exists(config_path):
        try:
            with open(config_path, "r") as f:
                file_config = json.load(f)
                config["api_url"] = config.get("api_url") or file_config.get("hf_api_url")
                config["api_token"] = config.get("api_token") or file_config.get("hf_token")
        except Exception as e:
            print(f"⚠️ Failed to load config.json: {e}")

    # Environment fallback
    config["api_url"] = config.get("api_url") or os.getenv("HF_API_URL")
    config["api_token"] = config.get("api_token") or os.getenv("HF_TOKEN")

    # Default check
    if not config.get("api_url"):
        config["api_url"] = "https://daris--esg-scoring-sme.hf.space/api"
        print("⚠️ Using default Hugging Face Space URL (edit config.json).")

    return config


# ------------------------------------------------------------
# 2️⃣ HTTP Session with Retry Support
# ------------------------------------------------------------
def make_session() -> requests.Session:
    session = requests.Session()
    retries = Retry(total=3, backoff_factor=0.5,
                    status_forcelist=[429, 500, 502, 503, 504])
    session.mount("https://", HTTPAdapter(max_retries=retries))
    return session


# ------------------------------------------------------------
# 3️⃣ Main API Call Wrapper
# ------------------------------------------------------------
def call_huggingface_inference(payload: Dict[str, Any],
                               endpoint: str = "predict",
                               files: Optional[List] = None,
                               config: Optional[Dict[str, str]] = None,
                               timeout: int = 60) -> Optional[Dict[str, Any]]:
    """
    Calls Hugging Face backend API (default endpoint: /predict).
    Supports JSON payloads and file uploads.
    """
    config = config or load_config()
    api_url = config.get("api_url", "").rstrip("/")
    api_token = config.get("api_token")

    if not api_url:
        _notify("❌ Missing Hugging Face API URL.")
        return None

    url = f"{api_url}/{endpoint.strip('/')}"
    headers = {"Accept": "application/json"}
    if api_token:
        headers["Authorization"] = f"Bearer {api_token}"

    session = make_session()
    data = None
    files_data = None

    # File upload support (if any files provided)
    if files:
        files_data = [("files", (f.name, f.getbuffer(), "application/octet-stream")) for f in files]
        data = {"payload": json.dumps(payload)}
    else:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload)

    try:
        response = session.post(url, headers=headers, data=data, files=files_data, timeout=timeout)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        _notify(f"⚠️ Request failed: {e}")
        return None


# ------------------------------------------------------------
# 4️⃣ Local Fallback
# ------------------------------------------------------------
def local_fallback_scoring(payload: Dict[str, Any]) -> Dict[str, Any]:
    """
    Simple local fallback if Hugging Face API is unavailable.
    This is used to keep the app functional offline.
    """
    responses = payload.get("responses", [])
    num_files = payload.get("num_files", 0)

    form_score = len(responses) * 3
    verify_score = num_files * 10
    external_score = 20
    final_score = 0.3 * form_score + 0.5 * verify_score + 0.2 * external_score

    return {
        "form_score": round(form_score, 2),
        "verify_score": round(verify_score, 2),
        "external_score": round(external_score, 2),
        "final_score": round(final_score, 2),
        "mode": "local_fallback"
    }


# ------------------------------------------------------------
# 5️⃣ Notification Utility
# ------------------------------------------------------------
def _notify(msg: str):
    """Prints or shows message (in Streamlit if available)."""
    if HAS_STREAMLIT:
        st.warning(msg)
    else:
        print(msg)


# ------------------------------------------------------------
# 6️⃣ Example Standalone Test
# ------------------------------------------------------------
if __name__ == "__main__":
    print("✅ Testing api_helpers.py")

    # sample payload
    sample_payload = {
        "responses": [
            {"question": "Does your company track carbon emissions?", "response": "Yes, publicly verified"}
        ],
        "num_files": 2,
        "meta": {"company": "Patagonia"}
    }

    config = load_config()
    result = call_huggingface_inference(sample_payload, endpoint="predict", config=config)

    if result:
        print("✅ API response:", result)
    else:
        print("⚠️ Using local fallback result:", local_fallback_scoring(sample_payload))
```

## 📁 `esg_scoring_sme_app/utils/external_validation.py`

```python
import os
import requests
import re
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Union

# Optional NLP tools
try:
    from transformers import pipeline
    HAS_TRANSFORMERS = True
except ImportError:
    HAS_TRANSFORMERS = False


# ------------------------------------------------------------
# 1️⃣ FETCH EXTERNAL NEWS / SOCIAL DATA
# ------------------------------------------------------------
def fetch_external_data(query: str,
                        source: str = "newsapi",
                        api_key: str = None,
                        days: int = 30,
                        limit: int = 10) -> List[Dict]:
    """
    Fetches recent articles or posts related to a company or ESG topic.
    Supports NewsAPI by default. Extendable to X/Twitter or GDELT.

    Returns: list of article dicts {title, description, url, publishedAt}
    """
    results = []
    since = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")

    if source == "newsapi":
        if not api_key:
            print("⚠️ Missing NewsAPI key, skipping external fetch.")
            return []
        url = (
            f"https://newsapi.org/v2/everything?q={query}&from={since}&sortBy=publishedAt"
            f"&language=en&pageSize={limit}&apiKey={api_key}"
        )
        try:
            res = requests.get(url, timeout=10)
            res.raise_for_status()
            data = res.json()
            for article in data.get("articles", []):
                results.append({
                    "source": article["source"]["name"],
                    "title": article["title"],
                    "description": article["description"],
                    "url": article["url"],
                    "publishedAt": article["publishedAt"]
                })
        except Exception as e:
            print(f"⚠️ Error fetching external data: {e}")

    # Extendable to other sources (X/Twitter, GDELT, etc.)
    return results


# ------------------------------------------------------------
# 2️⃣ SIMPLE TEXT RELEVANCE & SENTIMENT ANALYSIS
# ------------------------------------------------------------
def analyze_sentiment(text: str) -> float:
    """
    Returns a sentiment score between 0 (negative) and 1 (positive).
    """
    if not text:
        return 0.5
    if HAS_TRANSFORMERS:
        sentiment_analyzer = pipeline("sentiment-analysis")
        result = sentiment_analyzer(text[:512])[0]  # truncate long text
        return result["score"] if result["label"].lower() == "positive" else 1 - result["score"]
    # simple heuristic fallback
    positive_words = ["sustainability", "commitment", "award", "improve", "reduce", "support"]
    negative_words = ["violation", "pollution", "lawsuit", "fine", "controversy", "criticism"]
    score = 0.5
    for w in positive_words:
        if re.search(rf"\b{w}\b", text, re.IGNORECASE):
            score += 0.05
    for w in negative_words:
        if re.search(rf"\b{w}\b", text, re.IGNORECASE):
            score -= 0.05
    return max(0.0, min(score, 1.0))


def relevance_to_claim(claim: str, text: str) -> float:
    """
    Simple keyword overlap between claim and article text.
    Returns 0–1 relevance score.
    """
    claim_words = set(re.findall(r"\b[a-zA-Z]{4,}\b", claim.lower()))
    text_words = set(re.findall(r"\b[a-zA-Z]{4,}\b", text.lower()))
    if not claim_words or not text_words:
        return 0.0
    overlap = len(claim_words & text_words) / len(claim_words)
    return min(overlap, 1.0)


# ------------------------------------------------------------
# 3️⃣ MAIN EXTERNAL VALIDATION PIPELINE
# ------------------------------------------------------------
def validate_external_sources(company: str,
                              claims: List[Dict],
                              api_key: str = None) -> Dict[str, Union[float, pd.DataFrame]]:
    """
    Given a company name and ESG claims, checks recent external data
    to support or contradict them. Returns weighted validation score (0–100).
    """
    articles = fetch_external_data(company, api_key=api_key)
    if not articles:
        return {"external_score": 50.0, "details": pd.DataFrame()}

    records = []
    total_score = 0.0
    count = 0

    for claim in claims:
        c_text = claim.get("question", "")
        for art in articles:
            combined_text = f"{art['title']} {art.get('description', '')}"
            rel = relevance_to_claim(c_text, combined_text)
            sent = analyze_sentiment(combined_text)
            score = rel * sent
            records.append({
                "claim": c_text[:80] + "...",
                "source": art["source"],
                "title": art["title"],
                "relevance": round(rel, 2),
                "sentiment": round(sent, 2),
                "confidence": round(score, 2),
                "url": art["url"]
            })
            total_score += score
            count += 1

    avg_conf = total_score / max(count, 1)
    df = pd.DataFrame(records)
    return {"external_score": round(avg_conf * 100, 2), "details": df}


# ------------------------------------------------------------
# 4️⃣ COMBINE INTO WEIGHTED ESG SCORE
# ------------------------------------------------------------
def compute_external_weighted_score(company: str,
                                    claims: List[Dict],
                                    api_key: str = None) -> Dict[str, Union[float, pd.DataFrame]]:
    """
    Combines external data credibility into 20% ESG contribution.
    """
    result = validate_external_sources(company, claims, api_key)
    weighted = 0.2 * result["external_score"]
    result["weighted_contribution"] = round(weighted, 2)
    return result


# ------------------------------------------------------------
# 5️⃣ LOG RESULTS (optional)
# ------------------------------------------------------------
def log_external_validation(result: Dict, output_folder="logs") -> str:
    os.makedirs(output_folder, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(output_folder, f"external_validation_{ts}.csv")
    if "details" in result and not result["details"].empty:
        result["details"].to_csv(path, index=False)
    return path


# Example test run (optional)
if __name__ == "__main__":
    print("✅ Running external validation test...")
    sample_claims = [{"question": "Does your company report emissions?"}]
    output = compute_external_weighted_score("Patagonia", sample_claims, api_key=None)
    print(output)
```

## 📁 `esg_scoring_sme_app/utils/scoring.py`

```python
"""
utils/scoring.py

Combines:
 - form-based scoring (30%)
 - document verification (50%) via utils.verify
 - external validation (20%) via utils.external_validation

Functions:
 - map_response_to_score(response) -> int (0-3)
 - compute_form_score(responses, questions=None) -> dict
 - compute_final_esg_score(responses, uploaded_files, company=None, news_api_key=None, questions=None)
 - create_radar_figure(breakdown_dict) -> matplotlib.figure.Figure

Assumes:
 - `responses` is a list of dicts: {"id": int, "question": str, "response": str}
 - `questions` optionally is a list/dict loaded from data/questions.json (to pick per-question weights)
"""

from typing import List, Dict, Optional, Tuple
import math
import pandas as pd
import numpy as np
import os

# import verification & external modules (must exist)
from . import verify as verify_module
from . import external_validation as external_module

# plotting
import matplotlib.pyplot as plt


# -------------------------
# 0. Configuration / mapping
# -------------------------
# Default mapping from option text to numeric score (0..3)
DEFAULT_RESPONSE_MAP = {
    # Common patterns used in the questions.json we created earlier
    "no": 0,
    "none": 0,
    "no data collection": 0,
    "no policy": 0,
    "no targets": 0,
    "no system": 0,
    "no audits": 0,
    "no disclosure": 0,

    "partially": 1,
    "informal effort": 1,
    "informal monitoring": 1,
    "ad-hoc training": 1,
    "under development": 1,
    "planned targets": 1,
    "basic measures": 1,
    "draft policy": 1,
    "basic statement": 1,
    "limited awareness": 1,

    "collected internally": 2,
    "reported internally": 2,
    "yes, internally": 2,
    "implemented": 2,
    "regular programs": 2,
    "internal tracking": 2,
    "internal only": 2,
    "tracked annually": 2,
    "formal policy": 2,
    "formal targets": 2,
    "formal internal process": 2,
    "occasional projects": 2,
    "active investments": 2,

    "publicly reported and verified": 3,
    "yes, publicly verified": 3,
    "monitored and audited": 3,
    "more than 75%": 3,
    "publicly disclosed and verified": 3,
    "externally certified (e.g. iso 45001)": 3,
    "public reporting": 3,
    "external certification or audit": 3,
    "implemented and monitored": 3,
    "audited and verified disclosure": 3,
    "implemented and monitored with training": 3,
    "public and verified report": 3,
    "strategic, ongoing investments": 3,
    "certified (e.g., iso 27001)": 3
}


def normalize_text(s: str) -> str:
    if not isinstance(s, str):
        return ""
    return s.strip().lower()


def map_response_to_score(response: str, custom_map: Optional[Dict[str, int]] = None) -> int:
    """
    Map a textual response to an integer score 0..3.

    - Tries exact match in maps (custom_map then DEFAULT_RESPONSE_MAP)
    - Otherwise, tries fuzzy heuristics by keywords
    - Returns 0 if nothing matches.
    """
    if response is None:
        return 0
    r = normalize_text(response)
    # custom map priority
    if custom_map:
        for k, v in custom_map.items():
            if normalize_text(k) == r:
                return int(v)

    # exact default match
    if r in DEFAULT_RESPONSE_MAP:
        return int(DEFAULT_RESPONSE_MAP[r])

    # heuristics
    if any(tok in r for tok in ["no", "none", "not", "without"]):
        return 0
    if any(tok in r for tok in ["partial", "partially", "ad-hoc", "limited", "planned"]):
        return 1
    if any(tok in r for tok in ["yes", "implemented", "internal", "tracked", "active", "occasional"]):
        # differentiate "public" or "verified"
        if any(tok in r for tok in ["public", "verified", "audited", "certified", "external"]):
            return 3
        return 2
    # fallback
    return 0


# -------------------------
# 1. Form scoring (30%)
# -------------------------
def compute_form_score(responses: List[Dict],
                       questions: Optional[List[Dict]] = None,
                       form_weight: float = 0.30) -> Dict:
    """
    Compute normalized form score from responses.

    - `responses`: list of {"id", "question", "response"}
    - `questions` (optional): list of question dicts that may contain 'weight' (relative importance)
      If provided, we use these weights (normalized); otherwise equal weighting is used.
    - Returns dict with:
        - form_score (0..100)
        - weighted_contribution (form_weight * form_score)
        - details: DataFrame per-question (id, question, response, mapped_score, normalized_score, weight)
    """
    if not responses:
        return {"form_score": 0.0, "weighted_contribution": 0.0, "details": pd.DataFrame()}

    # build weight lookup if questions provided
    weight_map = {}
    if questions:
        try:
            for q in questions:
                qid = q.get("id")
                w = float(q.get("weight", 1.0))
                weight_map[qid] = w
        except Exception:
            weight_map = {}

    # compute raw scores and weights
    records = []
    for r in responses:
        qid = r.get("id", None)
        resp_text = r.get("response", "")
        mapped = map_response_to_score(resp_text)
        # default weight:
        w = weight_map.get(qid, 1.0)
        records.append({
            "id": qid,
            "question": r.get("question", "")[:300],
            "response": resp_text,
            "mapped_score": mapped,  # 0..3
            "weight": w
        })

    df = pd.DataFrame(records)
    if df.empty:
        return {"form_score": 0.0, "weighted_contribution": 0.0, "details": df}

    # normalized_per_question = mapped_score / 3 -> [0..1]
    df["normalized"] = df["mapped_score"] / 3.0
    # normalize weights to sum to 1 (so question weight distribution is preserved if provided)
    if df["weight"].sum() <= 0:
        df["norm_weight"] = 1.0 / len(df)
    else:
        df["norm_weight"] = df["weight"] / df["weight"].sum()

    # form_score in percent (0..100)
    form_score = float((df["normalized"] * df["norm_weight"]).sum() * 100.0)
    weighted_contribution = round(form_weight * form_score, 2)

    return {
        "form_score": round(form_score, 2),
        "weighted_contribution": weighted_contribution,
        "details": df
    }


# -------------------------
# 2. Final ESG composition
# -------------------------
def compute_final_esg_score(responses: List[Dict],
                            uploaded_files: List,
                            company: Optional[str] = None,
                            news_api_key: Optional[str] = None,
                            questions: Optional[List[Dict]] = None,
                            weights: Optional[Dict[str, float]] = None
                            ) -> Dict:
    """
    Compute the final ESG score combining:
      - Form (default 30%)
      - Verification docs (default 50%) -> via verify_module
      - External validation (default 20%) -> via external_module

    Parameters:
      - responses: list of {"id","question","response"}
      - uploaded_files: list of file-like objects (streamlit upload objects)
      - company: company name used for external validation (optional)
      - news_api_key: API key for external news (optional)
      - questions: question meta (optional)
      - weights: override default weights: {"form":0.3,"verify":0.5,"external":0.2}

    Returns:
      {
        "final_score": float (0..100),
        "breakdown": {
            "form": {...},
            "verify": {...},
            "external": {...}
        },
        "breakdown_summary": pd.DataFrame (rows for form,verify,external with numeric values)
      }
    """
    # default weights
    if weights is None:
        weights = {"form": 0.30, "verify": 0.50, "external": 0.20}
    # ensure they sum to 1.0 (normalize if not)
    total_w = sum(weights.values()) if weights else 1.0
    if total_w <= 0:
        weights = {"form": 0.30, "verify": 0.50, "external": 0.20}
        total_w = 1.0
    weights = {k: float(v) / total_w for k, v in weights.items()}

    # 1) compute form score
    form_result = compute_form_score(responses, questions=questions, form_weight=weights["form"])

    # 2) verification (calls utils.verify)
    try:
        verify_result = verify_module.compute_verification_weighted_score(responses, uploaded_files)
        # verify_result includes "verification_score" (0..100) and "weighted_contribution" (already multiplied by 0.5 in verify module)
        # But to avoid double-weighting, we will use verify_result["verification_score"] (0..100) and apply our weights here
        raw_verify_score = float(verify_result.get("verification_score", 0.0))
    except Exception as e:
        # fallback if verify module errors
        raw_verify_score = 0.0
        verify_result = {"verification_score": 0.0, "details": pd.DataFrame(), "error": str(e)}

    # 3) external validation
    try:
        external_result = external_module.compute_external_weighted_score(company or "", responses, api_key=news_api_key)
        raw_external_score = float(external_result.get("external_score", 50.0))
    except Exception as e:
        raw_external_score = 50.0  # neutral fallback
        external_result = {"external_score": raw_external_score, "details": pd.DataFrame(), "error": str(e)}

    # compute weighted contributions using normalized weights
    form_contrib = (form_result.get("form_score", 0.0) * weights["form"])
    verify_contrib = (raw_verify_score * weights["verify"])
    external_contrib = (raw_external_score * weights["external"])

    final_score = round(form_contrib + verify_contrib + external_contrib, 2)

    # breakdown DataFrame
    breakdown_rows = [
        {"component": "form", "raw_score": form_result.get("form_score", 0.0),
         "weight": weights["form"], "contribution": round(form_contrib, 2)},
        {"component": "verify", "raw_score": raw_verify_score,
         "weight": weights["verify"], "contribution": round(verify_contrib, 2)},
        {"component": "external", "raw_score": raw_external_score,
         "weight": weights["external"], "contribution": round(external_contrib, 2)}
    ]
    breakdown_df = pd.DataFrame(breakdown_rows)

    return {
        "final_score": final_score,
        "components": {
            "form": form_result,
            "verify": verify_result,
            "external": external_result
        },
        "breakdown_df": breakdown_df
    }


# -------------------------
# 3. Radar Chart helper
# -------------------------
def create_radar_figure(breakdown_dict: Dict[str, float],
                        title: str = "ESG Breakdown (score contributions)") -> "plt.Figure":
    """
    Create a radar chart (spider) using matplotlib.
    - breakdown_dict: {"Environment": value, "Social": value, "Governance": value}
      Values expected in 0..100 range. If values aren't present, fallback to zeros.

    Returns matplotlib Figure object that can be shown in Streamlit with st.pyplot(fig).
    """
    # Prepare categories & values
    categories = list(breakdown_dict.keys())
    values = [float(v) for v in breakdown_dict.values()]
    # ensure same length
    N = len(categories)
    if N == 0:
        raise ValueError("breakdown_dict must contain at least one category")
    # close the loop
    values += values[:1]
    angles = [n / float(N) * 2 * math.pi for n in range(N)]
    angles += angles[:1]

    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_subplot(111, polar=True)
    # draw one axe per variable + add labels
    plt.xticks(angles[:-1], categories)
    # draw ylabels
    ax.set_rlabel_position(30)
    yticks = [20, 40, 60, 80, 100]
    plt.yticks(yticks, [str(y) for y in yticks], fontsize=8)
    plt.ylim(0, 100)

    # plot data
    ax.plot(angles, values, linewidth=2, linestyle='solid')
    ax.fill(angles, values, alpha=0.25)
    plt.title(title)
    plt.tight_layout()
    return fig


# -------------------------
# 4. Utility: per-dimension breakdown
# -------------------------
def compute_dimension_scores(responses: List[Dict], questions: Optional[List[Dict]] = None) -> Dict[str, float]:
    """
    Aggregate form responses by ESG dimension (E, S, G).
    Returns per-dimension score 0..100.
    Expects responses with 'question' and 'response' where question is present in `questions`
    or the response dict contains a 'dimension' key.
    """
    # Build a mapping of question text/id -> dimension if questions provided
    qmap = {}
    if questions:
        for q in questions:
            qid = q.get("id")
            qtext = q.get("question", "")
            dim = q.get("dimension", None)
            if qid is not None:
                qmap[qid] = dim
            qmap[qtext] = dim

    # collect per-dimension normalized scores
    dims = {}
    counts = {}
    for r in responses:
        qid = r.get("id")
        qtext = r.get("question", "")
        dim = None
        if qid in qmap:
            dim = qmap.get(qid)
        elif qtext in qmap:
            dim = qmap.get(qtext)
        else:
            # try dimension field in response
            dim = r.get("dimension")

        if not dim:
            continue
        score = map_response_to_score(r.get("response", "")) / 3.0 * 100.0  # normalized to 0..100
        dims[dim] = dims.get(dim, 0.0) + score
        counts[dim] = counts.get(dim, 0) + 1

    final = {}
    for k, total in dims.items():
        c = counts.get(k, 1)
        final[k] = round(total / c, 2) if c > 0 else 0.0

    # ensure E,S,G keys exist
    for needed in ["E", "S", "G"]:
        final.setdefault(needed, 0.0)

    return final
```

## 📁 `esg_scoring_sme_app/utils/verify.py`

```python
import os
import re
import tempfile
import pandas as pd
from datetime import datetime
from typing import List, Dict, Union
from PyPDF2 import PdfReader
from docx import Document

# Optional: Use Hugging Face or fallback verification
try:
    from transformers import pipeline
    HAS_TRANSFORMERS = True
except ImportError:
    HAS_TRANSFORMERS = False


# ------------------------------------------------------------
# 1️⃣ DOCUMENT TEXT EXTRACTION
# ------------------------------------------------------------
def extract_text_from_file(uploaded_file) -> str:
    """
    Extracts text content from uploaded evidence files.
    Supports PDF, DOCX, and TXT.
    """
    text = ""
    filename = uploaded_file.name.lower()

    try:
        if filename.endswith(".pdf"):
            reader = PdfReader(uploaded_file)
            for page in reader.pages:
                text += page.extract_text() or ""

        elif filename.endswith(".docx"):
            doc = Document(uploaded_file)
            for para in doc.paragraphs:
                text += para.text + "\n"

        elif filename.endswith(".txt"):
            text = uploaded_file.read().decode("utf-8")

        else:
            print(f"⚠️ Unsupported file type: {filename}")
            return ""

    except Exception as e:
        print(f"⚠️ Error extracting text from {filename}: {e}")

    return text.strip()


# ------------------------------------------------------------
# 2️⃣ SIMPLE CLAIM-BASED VERIFICATION
# ------------------------------------------------------------
def heuristic_match_score(claim: str, text: str) -> float:
    """
    Simple heuristic score (0–1) based on overlapping ESG-related keywords.
    Used when AI model is unavailable.
    """
    if not text or not claim:
        return 0.0

    claim_words = set(re.findall(r"\b[a-zA-Z]{4,}\b", claim.lower()))
    text_words = set(re.findall(r"\b[a-zA-Z]{4,}\b", text.lower()))
    if not claim_words or not text_words:
        return 0.0

    overlap = len(claim_words & text_words)
    return min(overlap / len(claim_words), 1.0)


# ------------------------------------------------------------
# 3️⃣ AI-ASSISTED FACT CHECKING (OPTIONAL)
# ------------------------------------------------------------
def ai_fact_check(claim: str, evidence_text: str) -> float:
    """
    Uses a zero-shot classification model to determine
    if the evidence supports the ESG claim.
    Returns score 0–1.
    """
    if not HAS_TRANSFORMERS:
        return heuristic_match_score(claim, evidence_text)

    classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
    try:
        result = classifier(evidence_text[:512], candidate_labels=[claim, "unrelated"], multi_label=False)
        label = result["labels"][0]
        score = result["scores"][0] if label == claim else 1 - result["scores"][0]
        return float(score)
    except Exception as e:
        print(f"⚠️ AI verification error: {e}")
        return heuristic_match_score(claim, evidence_text)


# ------------------------------------------------------------
# 4️⃣ MAIN VERIFICATION FUNCTION
# ------------------------------------------------------------
def verify_documents(responses: List[Dict[str, str]], uploaded_files: List) -> Dict[str, Union[float, pd.DataFrame]]:
    """
    Core function that verifies uploaded evidence against SME form claims.
    Returns:
        {
          'verification_score': float,
          'details': pd.DataFrame
        }
    """
    if not uploaded_files:
        return {"verification_score": 0.0, "details": pd.DataFrame(columns=["file", "matched_claim", "confidence"])}

    verification_records = []
    total_score = 0.0
    doc_count = 0

    for file in uploaded_files:
        text = extract_text_from_file(file)
        if not text:
            verification_records.append({
                "file": file.name,
                "matched_claim": None,
                "confidence": 0.0
            })
            continue

        best_claim = None
        best_conf = 0.0

        for r in responses:
            claim = r.get("question", "")
            score = ai_fact_check(claim, text)
            if score > best_conf:
                best_claim = claim
                best_conf = score

        verification_records.append({
            "file": file.name,
            "matched_claim": best_claim[:80] + "..." if best_claim else None,
            "confidence": round(best_conf, 3)
        })

        total_score += best_conf
        doc_count += 1

    avg_conf = total_score / max(doc_count, 1)
    df = pd.DataFrame(verification_records)
    return {
        "verification_score": round(avg_conf * 100, 2),
        "details": df
    }


# ------------------------------------------------------------
# 5️⃣ WEIGHTED SCORING (50% COMPONENT)
# ------------------------------------------------------------
def compute_verification_weighted_score(responses: List[Dict], uploaded_files: List) -> Dict[str, Union[float, pd.DataFrame]]:
    """
    Integrates verification results into ESG composite score.
    """
    result = verify_documents(responses, uploaded_files)
    weighted_score = 0.5 * result["verification_score"]
    result["weighted_contribution"] = round(weighted_score, 2)
    return result


# ------------------------------------------------------------
# 6️⃣ LOGGING RESULTS (OPTIONAL)
# ------------------------------------------------------------
def log_verification_session(result: Dict, output_folder="logs") -> str:
    """
    Saves verification results to CSV for traceability or fine-tuning dataset building.
    """
    os.makedirs(output_folder, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(output_folder, f"verification_{ts}.csv")
    if "details" in result and not result["details"].empty:
        result["details"].to_csv(path, index=False)
    return path


# ------------------------------------------------------------
# 🔧 LOCAL TEST (optional standalone)
# ------------------------------------------------------------
if __name__ == "__main__":
    sample_responses = [
        {"question": "Does your company report carbon emissions annually?", "response": "Yes, publicly verified"},
        {"question": "Do you have a policy for gender equality?", "response": "Implemented and monitored"}
    ]
    print("✅ Running verify.py standalone test...")
    fake_files = []  # Replace with actual file objects in Streamlit for testing
    result = compute_verification_weighted_score(sample_responses, fake_files)
    print(result)
```

## 📁 `esg_scoring_sme_app/utils/visualization.py`

```python
"""
utils/visualization.py

Purpose:
Provide ESG score visualization utilities for Streamlit dashboards or reports.

Features:
 - ESG radar (spider) chart for E/S/G dimensions
 - Weighted component breakdown bar chart (form / verify / external)
 - Per-question contribution bar chart
 - Sentiment / relevance heatmap (for external validation analysis)

Dependencies:
 - matplotlib
 - seaborn (optional, for heatmap)
 - pandas
"""

import math
import matplotlib.pyplot as plt
import pandas as pd
from typing import Dict, List, Optional

# Optional import for better heatmaps
try:
    import seaborn as sns
    HAS_SEABORN = True
except ImportError:
    HAS_SEABORN = False


# ------------------------------------------------------------
# 1️⃣ ESG RADAR CHART (Environment / Social / Governance)
# ------------------------------------------------------------
def create_radar_chart(dimension_scores: Dict[str, float],
                       title: str = "ESG Dimension Breakdown") -> plt.Figure:
    """
    Creates a radar chart (spider plot) for ESG dimensions.
    Expects dict like {"E": 70, "S": 85, "G": 60}.
    """
    # Prepare categories & values
    labels = ["Environment", "Social", "Governance"]
    values = [dimension_scores.get("E", 0.0),
              dimension_scores.get("S", 0.0),
              dimension_scores.get("G", 0.0)]
    # close the polygon
    values += values[:1]

    N = len(labels)
    angles = [n / float(N) * 2 * math.pi for n in range(N)]
    angles += angles[:1]

    fig = plt.figure(figsize=(6, 6))
    ax = plt.subplot(111, polar=True)

    plt.xticks(angles[:-1], labels, fontsize=11)
    ax.set_rlabel_position(30)
    plt.yticks([20, 40, 60, 80, 100], ["20", "40", "60", "80", "100"], color="gray", size=8)
    plt.ylim(0, 100)

    ax.plot(angles, values, linewidth=2, linestyle="solid", label="ESG Dimension Score")
    ax.fill(angles, values, alpha=0.25)
    plt.title(title, size=14, y=1.08)
    plt.legend(loc="upper right", bbox_to_anchor=(0.1, 0.1))
    plt.tight_layout()
    return fig


# ------------------------------------------------------------
# 2️⃣ ESG COMPONENT BAR CHART (Form / Verify / External)
# ------------------------------------------------------------
def create_component_bar_chart(breakdown_df: pd.DataFrame,
                               title: str = "Component Contribution Breakdown") -> plt.Figure:
    """
    Visualize the weighted contribution of form, verification, and external validation.
    Expects DataFrame with columns: component, raw_score, weight, contribution.
    """
    if breakdown_df.empty:
        raise ValueError("breakdown_df cannot be empty")

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(breakdown_df["component"], breakdown_df["raw_score"], color="#70b879", alpha=0.8)
    for i, row in breakdown_df.iterrows():
        ax.text(i, row["raw_score"] + 1, f"{row['raw_score']:.1f}", ha="center", fontsize=10)

    ax.set_ylim(0, 100)
    ax.set_ylabel("Score (0–100)")
    ax.set_xlabel("Component")
    plt.title(title)
    plt.tight_layout()
    return fig


# ------------------------------------------------------------
# 3️⃣ PER-QUESTION SCORE BAR CHART
# ------------------------------------------------------------
def create_question_score_bar(df_form_details: pd.DataFrame,
                              top_n: int = 15,
                              title: str = "Per-Question ESG Compliance Scores") -> plt.Figure:
    """
    Shows top N ESG question scores for analysis.
    Expects DataFrame from compute_form_score with 'question' and 'normalized'.
    """
    if df_form_details.empty:
        raise ValueError("Form details DataFrame cannot be empty")

    df_plot = df_form_details.copy()
    df_plot["score_%"] = df_plot["normalized"] * 100
    df_plot = df_plot.sort_values(by="score_%", ascending=False).head(top_n)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.barh(df_plot["question"], df_plot["score_%"], color="#5aa469", alpha=0.8)
    ax.invert_yaxis()
    ax.set_xlabel("Score (%)")
    ax.set_title(title)
    plt.tight_layout()
    return fig


# ------------------------------------------------------------
# 4️⃣ SENTIMENT / RELEVANCE HEATMAP (for external validation)
# ------------------------------------------------------------
def create_sentiment_heatmap(df_external_details: pd.DataFrame,
                             title: str = "External Validation: Sentiment × Relevance") -> Optional[plt.Figure]:
    """
    Displays a heatmap for external validation analysis.
    Expects columns: 'relevance', 'sentiment', 'confidence', 'source' (optional).
    """
    if df_external_details.empty:
        return None

    if not HAS_SEABORN:
        print("⚠️ Seaborn not installed — skipping heatmap.")
        return None

    # Normalize and clip values to [0,1]
    df_external_details["relevance"] = df_external_details["relevance"].clip(0, 1)
    df_external_details["sentiment"] = df_external_details["sentiment"].clip(0, 1)
    df_external_details["confidence"] = df_external_details["confidence"].clip(0, 1)

    pivot = df_external_details.pivot_table(
        values="confidence",
        index=pd.cut(df_external_details["sentiment"], bins=5, labels=["0–0.2", "0.2–0.4", "0.4–0.6", "0.6–0.8", "0.8–1.0"]),
        columns=pd.cut(df_external_details["relevance"], bins=5, labels=["0–0.2", "0.2–0.4", "0.4–0.6", "0.6–0.8", "0.8–1.0"]),
        aggfunc="mean"
    )

    fig, ax = plt.subplots(figsize=(6, 5))
    sns.heatmap(pivot, cmap="Greens", annot=True, fmt=".2f", linewidths=0.5, ax=ax)
    ax.set_title(title)
    ax.set_xlabel("Relevance")
    ax.set_ylabel("Sentiment")
    plt.tight_layout()
    return fig


# ------------------------------------------------------------
# 5️⃣ COMPOSITE DASHBOARD (optional for Streamlit)
# ------------------------------------------------------------
def create_summary_dashboard(dimension_scores: Dict[str, float],
                             breakdown_df: pd.DataFrame,
                             df_form_details: pd.DataFrame,
                             df_external_details: Optional[pd.DataFrame] = None) -> List[plt.Figure]:
    """
    Returns a list of Matplotlib figures suitable for rendering in Streamlit.
    Includes radar chart, bar chart, question analysis, and optional heatmap.
    """
    figs = []
    try:
        figs.append(create_radar_chart(dimension_scores))
    except Exception as e:
        print(f"⚠️ Radar chart error: {e}")

    try:
        figs.append(create_component_bar_chart(breakdown_df))
    except Exception as e:
        print(f"⚠️ Component bar chart error: {e}")

    try:
        figs.append(create_question_score_bar(df_form_details))
    except Exception as e:
        print(f"⚠️ Question bar chart error: {e}")

    if df_external_details is not None and not df_external_details.empty:
        try:
            heatmap_fig = create_sentiment_heatmap(df_external_details)
            if heatmap_fig:
                figs.append(heatmap_fig)
        except Exception as e:
            print(f"⚠️ Heatmap creation error: {e}")

    return figs
```
