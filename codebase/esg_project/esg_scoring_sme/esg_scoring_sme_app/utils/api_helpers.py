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
