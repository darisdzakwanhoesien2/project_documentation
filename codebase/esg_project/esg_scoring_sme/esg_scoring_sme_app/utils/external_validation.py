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
