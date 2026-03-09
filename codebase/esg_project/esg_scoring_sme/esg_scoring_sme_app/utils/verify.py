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
