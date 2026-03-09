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
