# 📦 Full Code Dump — `esg_project/esg_complete`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
---
title: Esg Complete
emoji: 😻
colorFrom: blue
colorTo: red
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
pinned: false
---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
```

## 📁 `app.py`

```python
"""
app.py

Starter Gradio app for the "ESG Analytics & Explainability Suite" Hugging Face Space.
This file wires together the modules described in the architecture and provides metric
hooks, logging, and a minimal dashboard output. Each heavy module is expected to live
under `modules/` and implement the interface described below.

How to use
-----------
- Place this file in the repository root alongside `modules/`, `utils/`, and `data/`.
- Create minimal implementations for modules (summarization, absa, topic_modeling, etc.)
  (see README comments in each module).
- `pip install -r requirements.txt` (requirements sample included in repo)
- `python app.py` to launch locally (Gradio). On Hugging Face Spaces, `app.py` will be
  picked up automatically.

Notes
-----
- This starter focuses on orchestration, metrics, and safe defaults. Replace model
  placeholders with actual model-loading code and inference logic.
"""

import os
import sys
import time
import json
import logging
from pathlib import Path
from datetime import datetime

import pandas as pd
import gradio as gr

# ---- Adjust as you implement modules ----
# Each of the modules under `modules/` should implement the following functions:
# - init(config: dict) -> None
# - run(text: str, meta: dict) -> dict
# The returned dict must contain at least: {"success": bool, "result": <obj>, "metrics": { ... }}
# Example: modules/summarization.py run() returns {"success": True, "result": "...summary...", "metrics": {"rougeL": 0.65}}

# Attempt to import modules; fallback to stubs if missing.
MODULE_NAMES = [
    "summarization",
    "absa",
    "topic_modeling",
    "greenwashing",
    "knowledge_graph",
    "scoring",
    "framing",
    "cross_source",
]

MODULES = {}
BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)
HISTORY_CSV = RESULTS_DIR / "history.csv"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger("esg-space")


# ---- dynamic import helper ----
def import_module_stub(name: str):
    """Try to import modules.<name> from `modules/`. If not found, return a stub with the
    required interface so the app remains runnable during development."""
    try:
        # modules.<name> should exist
        mod = __import__(f"modules.{name}", fromlist=["*"])
        logger.info(f"Imported modules.{name}")
        return mod
    except Exception as e:
        logger.warning(f"Could not import modules.{name}: {e}. Using stub.")

        class Stub:
            def init(self, config: dict = None):
                self.config = config or {}

            def run(self, text: str, meta: dict = None):
                meta = meta or {}
                # Minimal dummy outputs per module name
                dummy_map = {
                    "summarization": {"summary": text[:512]},
                    "absa": {"aspects": [{"aspect": "climate", "sentiment": "neutral"}]},
                    "topic_modeling": {"topics": ["climate", "governance"]},
                    "greenwashing": {"flags": [], "score": 0.0},
                    "knowledge_graph": {"triples": []},
                    "scoring": {"esg_score": 50},
                    "framing": {"tone": "neutral"},
                    "cross_source": {"alignment": {"news_cosine": 0.5}},
                }
                return {"success": True, "result": dummy_map.get(name, {}), "metrics": {}}

        return Stub()


# Load modules or create stubs
for m in MODULE_NAMES:
    MODULES[m] = import_module_stub(m)
    try:
        MODULES[m].init({"name": m})
    except Exception:
        # some modules may not need init
        pass


# ---- Utilities: preprocessing and metrics ----
from typing import Dict

# Simple text extractor wrapper (replace with robust PDF/OCR pipeline in utils/preprocess.py)

def extract_text_from_file(fileobj) -> str:
    """Given a file-like object returned by Gradio (temp file path), extract text.
    For now we support plain text and rely on utils.preprocess for PDFs in production."""
    if fileobj is None:
        return ""

    # Gradio passes a dict-like object for files on Spaces; it might be a path string
    file_path = None
    if isinstance(fileobj, dict) and "name" in fileobj:
        file_path = fileobj["name"]
    elif isinstance(fileobj, str):
        file_path = fileobj
    elif hasattr(fileobj, "name"):
        file_path = fileobj.name

    if file_path is None:
        return ""

    ext = Path(file_path).suffix.lower()
    try:
        if ext in {".txt", ".md"}:
            return Path(file_path).read_text(encoding="utf8", errors="ignore")
        elif ext in {".pdf"}:
            # expect `utils.preprocess.extract_text_from_pdf` to exist in production
            try:
                from utils.preprocess import extract_text_from_pdf

                return extract_text_from_pdf(file_path)
            except Exception:
                logger.warning("PDF extraction util not implemented; returning empty string.")
                return ""
        else:
            # fallback: try to read as text
            return Path(file_path).read_text(encoding="utf8", errors="ignore")
    except Exception as e:
        logger.exception(f"Failed to read file {file_path}: {e}")
        return ""


def record_run(metadata: Dict, metrics: Dict):
    """Append a single run entry to history CSV for monitoring and model improvement."""
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "report_id": metadata.get("report_id", "local_upload"),
        "company": metadata.get("company", "-"),
        "modules": ",".join(sorted(metrics.keys())),
        "metrics_json": json.dumps(metrics),
    }
    df = pd.DataFrame([entry])
    if not HISTORY_CSV.exists():
        df.to_csv(HISTORY_CSV, index=False)
    else:
        df.to_csv(HISTORY_CSV, mode="a", header=False, index=False)


# ---- Orchestration: call modules and collect metrics ----

def run_full_pipeline(text: str, meta: dict = None) -> Dict:
    meta = meta or {}
    results = {}
    metrics = {}

    # Basic validations
    if not text or len(text.strip()) == 0:
        return {"success": False, "error": "Empty text provided"}

    # Section classifier / segmentation would normally run here. For now run modules on whole text.
    for name, module in MODULES.items():
        start = time.time()
        try:
            out = module.run(text, meta)
            duration = time.time() - start
            if not isinstance(out, dict) or "success" not in out:
                logger.warning(f"Module {name} returned unexpected format. Wrapping result.")
                out = {"success": True, "result": out, "metrics": {}}

            results[name] = out.get("result")
            # attach default timing metric
            mod_metrics = out.get("metrics", {})
            mod_metrics.setdefault("runtime", duration)
            metrics[name] = mod_metrics
        except Exception as e:
            logger.exception(f"Module {name} failed: {e}")
            results[name] = None
            metrics[name] = {"error": str(e)}

    # compute high-level aggregated metrics (example)
    aggregated = {
        "modules_run": len(MODULES),
        "timestamp": datetime.utcnow().isoformat(),
    }

    full_metrics = {**aggregated, **metrics}

    # persist run metadata
    record_run(meta, full_metrics)

    return {"success": True, "results": results, "metrics": full_metrics}


# ---- Small helpers for building the dashboard HTML ----

def build_basic_dashboard(results: dict, metrics: dict) -> str:
    """Constructs a simple HTML dashboard showing key outputs. Extend with templates in production."""
    lines = ["<div style='font-family: Inter, system-ui, -apple-system; padding:16px;'>"]
    lines.append(f"<h2>ESG Analysis Summary</h2>")

    # Summarization
    summary = results.get("summarization") or {}
    summary_text = summary if isinstance(summary, str) else summary.get("summary") if isinstance(summary, dict) else "(no summary)"
    
    # Move the replace operation outside the f-string
    formatted_summary_text = summary_text[:200].replace('\n', '<br>')
    lines.append(f"<h3>Summary</h3><p>{formatted_summary_text}{'...' if len(str(summary_text)) > 200 else ''}</p>")

    # ABSA
    absa = results.get("absa") or {}
    lines.append("<h3>Aspect-based Sentiment</h3>")
    if isinstance(absa, dict) and "aspects" in absa:
        lines.append("<ul>")
        for asp in absa.get("aspects", [])[:10]:
            lines.append(f"<li><b>{asp.get('aspect')}</b>: {asp.get('sentiment')}</li>")
        lines.append("</ul>")
    else:
        lines.append("<p>(no ABSA output)</p>")

    # Topics
    topics = results.get("topic_modeling") or {}
    tlist = topics.get("topics") if isinstance(topics, dict) else topics
    lines.append("<h3>Topics</h3>")
    lines.append(f"<p>{tlist}</p>")

    # Greenwashing quick flag
    gw = results.get("greenwashing") or {}
    lines.append("<h3>Greenwashing Check</h3>")
    if isinstance(gw, dict):
        flags = gw.get("flags", [])
        score = gw.get("score", None)
        lines.append(f"<p>flags: {flags or 'none'}</p>")
        lines.append(f"<p>score: {score}</p>")

    # simple metrics dump
    lines.append("<h3>Metrics (per module)</h3>")
    lines.append(f"<pre>{json.dumps(metrics, indent=2)[:2000]}</pre>")

    lines.append("</div>")
    return "\n".join(lines)


# ---- Gradio UI ----

def analyze_file(file, company_name, report_id):
    text = extract_text_from_file(file)
    meta = {"company": company_name or "[unknown]", "report_id": report_id or f"local_{int(time.time())}"}
    out = run_full_pipeline(text, meta)

    if not out.get("success"):
        return gr.update(value=f"Error: {out.get('error')}"), None

    results = out.get("results")
    metrics = out.get("metrics")
    dashboard_html = build_basic_dashboard(results, metrics)
    return dashboard_html, json.dumps(metrics, indent=2)


with gr.Blocks(title="ESG Analytics & Explainability Suite") as demo:
    gr.Markdown("# 🌍 ESG Analytics & Explainability Suite")
    with gr.Row():
        inp_file = gr.File(label="Upload ESG Report (PDF/TXT)")
        with gr.Column():
            company_name = gr.Textbox(label="Company name (optional)")
            report_id = gr.Textbox(label="Report ID (optional)")
            btn = gr.Button("Run Analysis")

    with gr.Tabs():
        with gr.TabItem("Dashboard"):
            out_html = gr.HTML("", label="Dashboard")
        with gr.TabItem("Metrics"):
            out_metrics = gr.Textbox(label="Metrics (JSON)", interactive=False)
        with gr.TabItem("History"):
            hist_btn = gr.Button("Load history")
            hist_table = gr.Dataframe(headers=["timestamp", "report_id", "company", "modules", "metrics_json"], interactive=False)

    btn.click(analyze_file, inputs=[inp_file, company_name, report_id], outputs=[out_html, out_metrics])

    def load_history():
        if not HISTORY_CSV.exists():
            return pd.DataFrame([], columns=["timestamp", "report_id", "company", "modules", "metrics_json"])[:0]
        df = pd.read_csv(HISTORY_CSV)
        return df

    hist_btn.click(lambda: load_history(), outputs=[hist_table])


# ---- CLI entrypoint for local dev/testing ----
if __name__ == "__main__":
    # Example: expose a small debug endpoint or run gradio locally
    port = int(os.environ.get("PORT", 7860))
    share = os.environ.get("GRADIO_SHARE", "False").lower() in ("true", "1", "yes")
    logger.info("Starting ESG Analytics Gradio app...")
    demo.launch(server_name="0.0.0.0", server_port=port, share=share)
```

## 📁 `modules/absa.py`

```python
"""
modules/absa.py

Aspect-Based Sentiment Analysis (ABSA) module for the ESG Analytics & Explainability Suite.

Interface:
- init(config: dict) -> None
- run(text: str, meta: dict) -> dict

Description:
Extracts ESG-relevant aspects (e.g., environment, social, governance) and their sentiment
(polarity: positive, neutral, negative) from text. The implementation combines:
- Transformer-based zero/few-shot classification for aspect sentiment.
- Rule-based fallback for environments without HF models.

Output structure:
{
  "success": true,
  "result": {
      "aspects": [
          {"aspect": "environment", "sentiment": "positive", "confidence": 0.87},
          {"aspect": "social", "sentiment": "neutral", "confidence": 0.54}
      ],
      "overall_sentiment": "positive"
  },
  "metrics": {
      "runtime": 2.3,
      "aspects_detected": 3
  }
}
"""

import time
import logging
import re
from typing import Dict, Any, List

logger = logging.getLogger("esg-space.absa")

# Default model for aspect sentiment (small model for HF Spaces)
DEFAULT_MODEL = "cardiffnlp/twitter-roberta-base-sentiment-latest"
ASPECTS = ["environment", "social", "governance", "diversity", "climate", "safety", "ethics"]

PIPELINE = None
DEVICE = "cpu"


def init(config: Dict[str, Any] = None):
    global PIPELINE, DEVICE
    cfg = config or {}
    model_name = cfg.get("model_name", DEFAULT_MODEL)

    try:
        import torch
        from transformers import pipeline

        DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
        PIPELINE = pipeline(
            "sentiment-analysis",
            model=model_name,
            device=0 if DEVICE == "cuda" else -1,
        )
        logger.info(f"Loaded ABSA model {model_name} on {DEVICE}")
    except Exception as e:
        logger.warning(f"Failed to load ABSA model {model_name}: {e}. Using rule-based fallback.")
        PIPELINE = None


def _simple_sentiment(text: str) -> str:
    """A basic lexical rule-based sentiment fallback."""
    positive_words = ["improve", "reduce", "achieve", "sustainable", "positive", "growth", "diverse"]
    negative_words = ["risk", "emission", "scandal", "violation", "negative", "pollution", "corruption"]
    pos = sum(w in text.lower() for w in positive_words)
    neg = sum(w in text.lower() for w in negative_words)
    if pos > neg:
        return "positive"
    elif neg > pos:
        return "negative"
    else:
        return "neutral"


def _split_sentences(text: str) -> List[str]:
    return re.split(r'(?<=[.!?])\s+', text.strip())


def run(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    start_time = time.time()
    meta = meta or {}

    if not text or len(text.strip()) == 0:
        return {"success": False, "result": {}, "metrics": {"error": "empty_text"}}

    try:
        aspects_detected = []
        sentences = _split_sentences(text)

        for asp in ASPECTS:
            # Find sentences mentioning the aspect
            related = [s for s in sentences if asp.lower() in s.lower()]
            if not related:
                continue

            joined_text = " ".join(related)
            if PIPELINE is not None:
                try:
                    result = PIPELINE(joined_text[:512])[0]  # limit length for inference safety
                    label = result.get("label", "NEUTRAL").lower()
                    score = float(result.get("score", 0.0))
                    sentiment = "positive" if "pos" in label else "negative" if "neg" in label else "neutral"
                except Exception as e:
                    logger.warning(f"ABSA pipeline failed for {asp}: {e}")
                    sentiment = _simple_sentiment(joined_text)
                    score = 0.5
            else:
                sentiment = _simple_sentiment(joined_text)
                score = 0.5

            aspects_detected.append({
                "aspect": asp,
                "sentiment": sentiment,
                "confidence": round(score, 3)
            })

        if not aspects_detected:
            # Fallback: overall sentiment from entire text
            overall = _simple_sentiment(text)
            aspects_detected = [{"aspect": "overall", "sentiment": overall, "confidence": 0.5}]

        # Determine overall sentiment (majority vote)
        sentiments = [a["sentiment"] for a in aspects_detected]
        overall_sentiment = max(set(sentiments), key=sentiments.count)

        metrics = {
            "runtime": time.time() - start_time,
            "aspects_detected": len(aspects_detected),
        }

        result = {
            "aspects": aspects_detected,
            "overall_sentiment": overall_sentiment,
        }

        return {"success": True, "result": result, "metrics": metrics}

    except Exception as e:
        logger.exception(f"ABSA run failed: {e}")
        return {"success": False, "result": {}, "metrics": {"error": str(e)}}
```

## 📁 `modules/composite_analysis.py`

```python
"""
modules/composite_analysis.py

Composite ESG Analysis Orchestrator
-----------------------------------
Coordinates all submodules:
- Summarization
- ABSA (Aspect-Based Sentiment)
- Topic Modeling
- ESG Scoring
- Greenwashing
- Fact Checking
- Framing
- Cross-Source Alignment
- Knowledge Graph Extraction
- Metrics Aggregation

Purpose:
Runs all analytic modules sequentially or selectively, merges results,
and produces an interpretable ESG intelligence summary.

Output Example:
{
  "success": true,
  "result": {
      "summary": "...",
      "modules": {...},
      "metrics": {...}
  },
  "runtime": 14.2
}
"""

import time
import logging
from typing import Dict, Any

# Submodules
from modules import (
    summarization,
    absa,
    topic_modeling,
    scoring,
    greenwashing,
    fact_checking,
    framing,
    cross_source,
    knowledge_graph
)
from utils import metrics

logger = logging.getLogger("esg-space.composite")


def init_all(config: Dict[str, Any] = None):
    """Initialize all submodules with shared config."""
    cfg = config or {}
    summarization.init(cfg.get("summarization", {}))
    absa.init(cfg.get("absa", {}))
    topic_modeling.init(cfg.get("topic_modeling", {}))
    scoring.init(cfg.get("scoring", {}))
    greenwashing.init(cfg.get("greenwashing", {}))
    fact_checking.init(cfg.get("fact_checking", {}))
    framing.init(cfg.get("framing", {}))
    cross_source.init(cfg.get("cross_source", {}))
    knowledge_graph.init(cfg.get("knowledge_graph", {}))
    logger.info("All ESG modules initialized successfully.")


def run_all(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Run all ESG analytic modules and aggregate results.
    meta may include optional external corpora or configurations.
    """
    start = time.time()
    meta = meta or {}
    results = {}

    try:
        # --- Summarization ---
        results["summarization"] = summarization.run(text, meta.get("summarization", {}))

        # --- Aspect-Based Sentiment Analysis ---
        results["absa"] = absa.run(text, meta.get("absa", {}))

        # --- Topic Modeling ---
        results["topic_modeling"] = topic_modeling.run(text, meta.get("topic_modeling", {}))

        # --- ESG Scoring ---
        results["scoring"] = scoring.run(text, meta.get("scoring", {}))

        # --- Greenwashing Detection ---
        results["greenwashing"] = greenwashing.run(text, meta.get("greenwashing", {}))

        # --- Fact Checking ---
        results["fact_checking"] = fact_checking.run(text, meta.get("fact_checking", {}))

        # --- Framing & Tone Analysis ---
        results["framing"] = framing.run(text, meta.get("framing", {}))

        # --- Cross-Source Comparison ---
        results["cross_source"] = cross_source.run(
            text,
            meta.get("cross_source", {"external_sources": meta.get("external_sources", [])})
        )

        # --- Knowledge Graph Extraction ---
        results["knowledge_graph"] = knowledge_graph.run(text, meta.get("knowledge_graph", {}))

        # --- Metrics Aggregation ---
        metrics_result = metrics.aggregate_metrics(
            esg_scores=results["scoring"]["result"].get("esg_scores", {}),
            absa_results=results["absa"]["result"].get("aspects", []),
            topic_info=results["topic_modeling"]["result"].get("topic_info", []),
            cross_source_result=results["cross_source"]["result"],
            greenwashing_result=results["greenwashing"]["result"],
            framing_result=results["framing"]["result"],
            graph_result=results["knowledge_graph"]["result"],
        )
        results["metrics"] = metrics_result

        runtime = round(time.time() - start, 3)

        # --- Final consolidated response ---
        final_summary = {
            "summary": results["summarization"]["result"].get("summary", "")[:1500],
            "modules": {
                "absa": results["absa"]["result"],
                "topic_modeling": results["topic_modeling"]["result"],
                "scoring": results["scoring"]["result"],
                "greenwashing": results["greenwashing"]["result"],
                "fact_checking": results["fact_checking"]["result"],
                "framing": results["framing"]["result"],
                "cross_source": results["cross_source"]["result"],
                "knowledge_graph": results["knowledge_graph"]["result"],
            },
            "metrics": metrics_result["result"],
            "runtime": runtime,
        }

        return {"success": True, "result": final_summary, "runtime": runtime}

    except Exception as e:
        logger.exception(f"Composite analysis failed: {e}")
        return {"success": False, "result": {}, "runtime": round(time.time() - start, 3)}
```

## 📁 `modules/cross_source.py`

```python
"""
modules/cross_source.py

Cross-Source Alignment Module for ESG Analytics & Explainability Suite.

Interface:
- init(config: dict) -> None
- run(text: str, meta: dict) -> dict

Purpose:
Compares corporate ESG report text with external narratives (e.g., news, NGO data, or social media)
to detect tone or content divergence — a signal of potential greenwashing or perception mismatch.

Output Example:
{
  "success": true,
  "result": {
      "alignment_score": 0.72,
      "tone_difference": 0.18,
      "external_sentiment": "negative",
      "report_sentiment": "positive",
      "alignment_type": "divergent",
      "examples": [
          {"source": "Reuters", "text": "NGO criticized emission data...", "similarity": 0.82}
      ]
  },
  "metrics": {"runtime": 1.45, "sources_compared": 5}
}
"""

import re
import time
import logging
import numpy as np
from typing import Dict, Any, List

logger = logging.getLogger("esg-space.cross_source")

EMBEDDER = None
SENTIMENT_PIPELINE = None


def init(config: Dict[str, Any] = None):
    """Initialize embedding and sentiment analysis models."""
    global EMBEDDER, SENTIMENT_PIPELINE
    cfg = config or {}

    try:
        from sentence_transformers import SentenceTransformer
        EMBEDDER = SentenceTransformer(cfg.get("embedding_model", "all-MiniLM-L6-v2"))
        logger.info("Sentence embedding model loaded successfully.")
    except Exception as e:
        logger.warning(f"Failed to load embedder: {e}")
        EMBEDDER = None

    try:
        from transformers import pipeline
        SENTIMENT_PIPELINE = pipeline(
            "sentiment-analysis",
            model=cfg.get("sentiment_model", "cardiffnlp/twitter-roberta-base-sentiment-latest")
        )
        logger.info("Sentiment pipeline loaded successfully.")
    except Exception as e:
        logger.warning(f"Failed to load sentiment model: {e}")
        SENTIMENT_PIPELINE = None


def _simple_sentiment(text: str) -> str:
    """Lightweight rule-based sentiment fallback."""
    pos_words = ["progress", "improve", "reduce", "achieve", "commit", "positive"]
    neg_words = ["risk", "violation", "controversy", "fine", "scandal", "negative"]
    pos = sum(w in text.lower() for w in pos_words)
    neg = sum(w in text.lower() for w in neg_words)
    if pos > neg:
        return "positive"
    elif neg > pos:
        return "negative"
    return "neutral"


def _compute_sentiment(text: str) -> str:
    """Use model or fallback to get sentiment."""
    if SENTIMENT_PIPELINE is not None:
        try:
            res = SENTIMENT_PIPELINE(text[:512])[0]
            label = res.get("label", "neutral").lower()
            if "pos" in label:
                return "positive"
            elif "neg" in label:
                return "negative"
            return "neutral"
        except Exception as e:
            logger.warning(f"Sentiment pipeline failed: {e}")
    return _simple_sentiment(text)


def _embedding_similarity(a: str, b: str) -> float:
    """Compute cosine similarity between two texts."""
    if EMBEDDER is None:
        return 0.5  # neutral default
    try:
        vecs = EMBEDDER.encode([a, b])
        sim = np.dot(vecs[0], vecs[1]) / (np.linalg.norm(vecs[0]) * np.linalg.norm(vecs[1]) + 1e-9)
        return float(round(sim, 3))
    except Exception as e:
        logger.warning(f"Embedding similarity failed: {e}")
        return 0.5


def run(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    """
    Compare ESG report text with external sources.

    meta may include:
      - external_sources: list of dicts with {'source': str, 'text': str}
      - threshold: alignment similarity threshold
    """
    start = time.time()
    meta = meta or {}
    threshold = float(meta.get("threshold", 0.75))

    if not text or len(text.strip()) == 0:
        return {"success": False, "result": {}, "metrics": {"error": "empty_text"}}

    external_sources = meta.get("external_sources", [])
    if not external_sources:
        # Demo fallback: built-in sample data
        external_sources = [
            {"source": "Reuters 2023", "text": "Company X faced criticism for overstating emission reductions."},
            {"source": "NGO Report", "text": "Investigation found inconsistencies in sustainability claims."},
            {"source": "Financial Times", "text": "Investors praised the firm's renewable expansion."},
        ]

    try:
        report_sentiment = _compute_sentiment(text)
        sims = []
        examples = []
        sentiments = []

        for ext in external_sources:
            src_text = ext.get("text", "")
            sim = _embedding_similarity(text, src_text)
            sims.append(sim)
            ext_sent = _compute_sentiment(src_text)
            sentiments.append(ext_sent)
            if sim > threshold:
                examples.append({"source": ext.get("source", "unknown"), "text": src_text, "similarity": sim})

        alignment_score = float(np.mean(sims)) if sims else 0.0

        # Compute tone divergence: +1 (positive), 0 (neutral), -1 (negative)
        mapping = {"positive": 1, "neutral": 0, "negative": -1}
        tone_diff = abs(mapping.get(report_sentiment, 0) - np.mean([mapping.get(s, 0) for s in sentiments]))

        alignment_type = (
            "aligned" if alignment_score >= 0.75 and tone_diff < 0.5
            else "divergent" if alignment_score >= 0.5 else "unrelated"
        )

        result = {
            "alignment_score": round(alignment_score, 3),
            "tone_difference": round(float(tone_diff), 3),
            "external_sentiment": max(set(sentiments), key=sentiments.count),
            "report_sentiment": report_sentiment,
            "alignment_type": alignment_type,
            "examples": examples[:5],
        }

        metrics = {
            "runtime": round(time.time() - start, 3),
            "sources_compared": len(external_sources),
        }

        return {"success": True, "result": result, "metrics": metrics}

    except Exception as e:
        logger.exception(f"Cross-source comparison failed: {e}")
        return {"success": False, "result": {}, "metrics": {"error": str(e)}}
```

## 📁 `modules/fact_checking.py`

```python
"""
modules/fact_checking.py

Fact-checking / verification module for ESG Analytics Space.

Interface:
- init(config: dict) -> None
- run(text: str, meta: dict) -> dict

Behavior:
- Extracts candidate factual claims from text (numerical claims, "we reduced CO2 by 30%", "target 2030", etc.).
- Uses a retrieval step (sentence-transformers + optional FAISS) to find supporting/contradicting evidence from an "evidence corpus" supplied via meta or loaded during init.
- Uses an NLI model (RO-BERTa MNLI or similar) to check entailment/contradiction between claim and evidence.
- Returns structured results with per-claim evidence, NLI verdicts, and aggregated metrics.

Notes:
- This is a lightweight/robust starter: for production you should provide a curated evidence corpus (news, NGO reports, emissions registries, regulatory filings).
- If FAISS is unavailable or corpus is small, the module falls back to simple keyword matching.
"""

"""
modules/fact_checking.py

Fact-checking / verification module for ESG Analytics Space with demo evidence corpus.

Enhancements:
- Includes a small built-in evidence corpus (sample news and sustainability registry snippets)
  for out-of-the-box testing.
- Adds optional FAISS index builder for fast large-corpus retrieval.
"""

import logging
import re
import time
from typing import Dict, Any, List, Tuple

logger = logging.getLogger("esg-space.fact_checking")

# Default models
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
NLI_MODEL = "roberta-large-mnli"

# Globals
EMBEDDER = None
NLI_PIPELINE = None
FAISS_INDEX = None
EVIDENCE_CORPUS = []  # list of dicts: {"id":..., "text":...}
EMBEDDINGS = None

# --- Demo evidence corpus ---
DEMO_EVIDENCE = [
    {
        "id": 0,
        "source": "Reuters 2023",
        "text": "Global CO2 emissions from the energy sector increased by 0.8% in 2022, according to the International Energy Agency.",
    },
    {
        "id": 1,
        "source": "UNFCCC Registry",
        "text": "Many countries committed to achieving net-zero greenhouse gas emissions by 2050 under the Paris Agreement.",
    },
    {
        "id": 2,
        "source": "NGO Report 2022",
        "text": "Company X was fined in 2021 for misreporting its water usage data.",
    },
    {
        "id": 3,
        "source": "Bloomberg ESG Insight",
        "text": "Renewable energy investment reached record levels in 2023, with solar capacity expanding by 25%.",
    },
    {
        "id": 4,
        "source": "CDP Climate Database",
        "text": "Company Y reported a 30% reduction in Scope 1 and 2 emissions between 2019 and 2022.",
    },
]


def init(config: Dict[str, Any] = None):
    """Load models and optionally an evidence corpus.

    config may include:
      - evidence_corpus: list of texts or path to JSONL
      - use_faiss: bool
      - embedding_model, nli_model
    """
    global EMBEDDER, NLI_PIPELINE, EVIDENCE_CORPUS, EMBEDDINGS, FAISS_INDEX
    cfg = config or {}
    emb_name = cfg.get("embedding_model", EMBEDDING_MODEL)
    nli_name = cfg.get("nli_model", NLI_MODEL)

    try:
        from sentence_transformers import SentenceTransformer
        from transformers import pipeline

        EMBEDDER = SentenceTransformer(emb_name)
        NLI_PIPELINE = pipeline("text-classification", model=nli_name, tokenizer=nli_name)
        logger.info(f"Loaded embedder {emb_name} and NLI model {nli_name}")
    except Exception as e:
        logger.exception(f"Failed to load embedding or NLI models: {e}")
        EMBEDDER = None
        NLI_PIPELINE = None

    # load demo evidence corpus by default
    corpus = cfg.get("evidence_corpus", DEMO_EVIDENCE)
    if isinstance(corpus, list):
        EVIDENCE_CORPUS = [{"id": i, "text": str(d["text"])} if isinstance(d, dict) else {"id": i, "text": str(d)} for i, d in enumerate(corpus)]
    else:
        EVIDENCE_CORPUS = DEMO_EVIDENCE

    # Precompute embeddings if possible
    if EMBEDDER is not None and EVIDENCE_CORPUS:
        texts = [d["text"] for d in EVIDENCE_CORPUS]
        try:
            EMBEDDINGS = EMBEDDER.encode(texts, show_progress_bar=False)
            if cfg.get("use_faiss", False):
                _build_faiss_index(EMBEDDINGS)
        except Exception as e:
            logger.warning(f"Embedding computation failed: {e}")
            EMBEDDINGS = None


def _build_faiss_index(vectors):
    """Build FAISS index for embeddings if available."""
    global FAISS_INDEX
    try:
        import faiss
        import numpy as np

        dim = vectors.shape[1] if hasattr(vectors, 'shape') else len(vectors[0])
        FAISS_INDEX = faiss.IndexFlatIP(dim)
        vectors = vectors.astype('float32') if hasattr(vectors, 'astype') else np.array(vectors, dtype='float32')
        FAISS_INDEX.add(vectors)
        logger.info(f"FAISS index built with {len(vectors)} vectors.")
    except Exception as e:
        logger.warning(f"Failed to build FAISS index: {e}")
        FAISS_INDEX = None


def _extract_candidate_claims(text: str) -> List[str]:
    if not text:
        return []
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    candidates = []
    for s in sentences:
        if len(s) < 20:
            continue
        if re.search(r"\d{2,}%|\d+\s?%|\d{4}|\d+\s?(tons|tCO2|kg|MWh|GWh|USD|EUR)", s, re.IGNORECASE):
            candidates.append(s.strip())
            continue
        if re.search(r"\b(reduc|increase|target|commit|aim|pledge|intend)\b", s, re.IGNORECASE):
            candidates.append(s.strip())
    seen = set()
    unique = []
    for c in candidates:
        if c not in seen:
            unique.append(c)
            seen.add(c)
    return unique


def _retrieve_evidence(claim: str, top_k: int = 3) -> List[Dict[str, Any]]:
    if not EVIDENCE_CORPUS:
        return []
    try:
        import numpy as np
        if FAISS_INDEX is not None and EMBEDDER is not None:
            q_emb = EMBEDDER.encode([claim])[0].astype('float32')
            D, I = FAISS_INDEX.search(np.array([q_emb]), top_k)
            results = []
            for idx, dist in zip(I[0], D[0]):
                results.append({"id": EVIDENCE_CORPUS[idx]["id"], "text": EVIDENCE_CORPUS[idx]["text"], "score": float(dist)})
            return results
    except Exception as e:
        logger.warning(f"FAISS retrieval failed: {e}")

    # fallback to cosine sim if FAISS unavailable
    if EMBEDDER is not None and EMBEDDINGS is not None:
        import numpy as np
        q_emb = EMBEDDER.encode([claim])[0]
        sims = (EMBEDDINGS @ q_emb) / ((np.linalg.norm(EMBEDDINGS, axis=1) * (np.linalg.norm(q_emb) + 1e-9)) + 1e-9)
        idxs = sims.argsort()[::-1][:top_k]
        return [{"id": EVIDENCE_CORPUS[i]["id"], "text": EVIDENCE_CORPUS[i]["text"], "score": float(sims[i])} for i in idxs]

    # fallback keyword matching
    kws = re.findall(r"\w+", claim)
    matches = []
    for d in EVIDENCE_CORPUS:
        score = sum(1 for k in kws if re.search(rf"\b{re.escape(k)}\b", d["text"], re.IGNORECASE))
        if score > 0:
            matches.append((score, d))
    matches.sort(key=lambda x: x[0], reverse=True)
    return [{"id": d["id"], "text": d["text"], "score": float(score)} for score, d in matches[:top_k]]


def _nli_check(claim: str, evidence: str) -> Tuple[str, float]:
    if NLI_PIPELINE is None:
        return "NEUTRAL", 0.0
    try:
        res = NLI_PIPELINE(f"{evidence}\n\n{claim}")
        if isinstance(res, list) and res:
            label = res[0].get("label")
            score = float(res[0].get("score", 0.0))
            return label, score
        return "NEUTRAL", 0.0
    except Exception as e:
        logger.warning(f"NLI failed: {e}")
        return "NEUTRAL", 0.0


def run(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    start = time.time()
    meta = meta or {}
    if not text or not isinstance(text, str) or len(text.strip()) == 0:
        return {"success": False, "result": {}, "metrics": {"error": "empty_text"}}

    if meta.get("evidence_corpus"):
        try:
            global EVIDENCE_CORPUS, EMBEDDINGS, FAISS_INDEX
            EVIDENCE_CORPUS = [{"id": i, "text": str(t)} for i, t in enumerate(meta["evidence_corpus"])]
            if EMBEDDER is not None:
                EMBEDDINGS = EMBEDDER.encode([d["text"] for d in EVIDENCE_CORPUS], show_progress_bar=False)
                if meta.get("use_faiss", False):
                    _build_faiss_index(EMBEDDINGS)
        except Exception as e:
            logger.warning(f"Failed to override evidence corpus: {e}")

    claims = _extract_candidate_claims(text)
    results = []
    top_k = int(meta.get("top_k", 3))

    for claim in claims:
        evs = _retrieve_evidence(claim, top_k=top_k)
        ev_results = []
        for ev in evs:
            verdict, conf = _nli_check(claim, ev["text"])
            ev_results.append({"evidence_id": ev["id"], "evidence_text": ev["text"], "score": ev.get("score", 0.0), "nli": verdict, "nli_conf": conf})

        statuses = [e["nli"] for e in ev_results]
        if "ENTAILMENT" in statuses:
            status = "SUPPORTED"
        elif "CONTRADICTION" in statuses:
            status = "CONTRADICTED"
        elif ev_results:
            status = "INCONCLUSIVE"
        else:
            status = "NO_EVIDENCE"

        results.append({"claim": claim, "status": status, "evidence": ev_results})

    metrics = {"runtime": time.time() - start, "claims_found": len(claims)}
    return {"success": True, "result": {"claims": results, "corpus_size": len(EVIDENCE_CORPUS)}, "metrics": metrics}
```

## 📁 `modules/framing.py`

```python
"""
modules/framing.py

Framing and Narrative Analysis Module for ESG Analytics & Explainability Suite.

Interface:
- init(config: dict) -> None
- run(text: str, meta: dict) -> dict

Purpose:
Analyze the *framing style* and *tone* of ESG disclosures — how the company positions itself
(e.g., as a leader, a follower, or a passive reporter). This helps interpret intent and communication style
beyond sentiment.

Output Example:
{
  "success": true,
  "result": {
      "dominant_frame": "leadership",
      "tone": "optimistic",
      "frame_scores": {
          "leadership": 0.71,
          "compliance": 0.42,
          "defensive": 0.29,
          "neutral": 0.50
      },
      "key_sentences": [
          "We lead our industry in renewable innovation.",
          "We are fully compliant with sustainability regulations."
      ]
  },
  "metrics": {"runtime": 1.3, "sentences_analyzed": 120}
}
"""

import re
import time
import logging
import numpy as np
from typing import Dict, Any, List

logger = logging.getLogger("esg-space.framing")

# Globals
CLASSIFIER = None
DEVICE = "cpu"


def init(config: Dict[str, Any] = None):
    """Load optional transformer-based classifier for tone detection."""
    global CLASSIFIER, DEVICE
    cfg = config or {}

    try:
        import torch
        from transformers import pipeline
        DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
        model_name = cfg.get("model_name", "cardiffnlp/twitter-roberta-base-sentiment-latest")
        CLASSIFIER = pipeline("text-classification", model=model_name, device=0 if DEVICE == "cuda" else -1)
        logger.info(f"Framing sentiment model {model_name} loaded on {DEVICE}")
    except Exception as e:
        logger.warning(f"Failed to load tone classifier: {e}. Using rule-based fallback.")
        CLASSIFIER = None


# Rule-based patterns for framing
FRAMING_PATTERNS = {
    "leadership": [
        r"\\b(lead|pioneer|innovate|drive|champion|transform)\\b",
        r"\\b(setting|set) (the )?standard\\b",
    ],
    "compliance": [
        r"\\b(comply|regulation|standard|requirement|policy|report)\\b",
        r"\\b(in accordance with|according to|guided by)\\b",
    ],
    "defensive": [
        r"\\b(challenge|risk|criticism|addressed|remediated|fined)\\b",
        r"\\b(despite|however|we acknowledge)\\b",
    ],
    "optimistic": [
        r"\\b(progress|achieve|commit|growth|improvement|success|future)\\b"
    ],
}


def _extract_sentences(text: str) -> List[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\\s+", text.strip()) if len(s.strip()) > 10]


def _match_patterns(sentences: List[str]) -> Dict[str, List[str]]:
    """Identify sentences matching each frame pattern."""
    frames = {k: [] for k in FRAMING_PATTERNS.keys()}
    for s in sentences:
        for frame, patterns in FRAMING_PATTERNS.items():
            if any(re.search(p, s, re.IGNORECASE) for p in patterns):
                frames[frame].append(s)
    return frames


def _estimate_frame_scores(frames: Dict[str, List[str]], total: int) -> Dict[str, float]:
    """Compute normalized frame intensity scores."""
    scores = {f: len(sents) / max(1, total) for f, sents in frames.items()}
    # Add a neutral baseline
    scores["neutral"] = max(0.0, 1.0 - sum(scores.values()))
    return {k: round(v, 3) for k, v in scores.items()}


def _detect_tone(text: str) -> str:
    """Detect tone: optimistic / neutral / defensive."""
    if CLASSIFIER is not None:
        try:
            res = CLASSIFIER(text[:512])[0]
            label = res.get("label", "neutral").lower()
            if "pos" in label:
                return "optimistic"
            elif "neg" in label:
                return "defensive"
            return "neutral"
        except Exception as e:
            logger.warning(f"Tone detection failed: {e}")
    # fallback
    if re.search(r"\\b(progress|growth|commit|success)\\b", text, re.IGNORECASE):
        return "optimistic"
    elif re.search(r"\\b(challenge|risk|fine|criticism)\\b", text, re.IGNORECASE):
        return "defensive"
    return "neutral"


def run(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    start = time.time()
    meta = meta or {}

    if not text or len(text.strip()) == 0:
        return {"success": False, "result": {}, "metrics": {"error": "empty_text"}}

    try:
        sentences = _extract_sentences(text)
        frames = _match_patterns(sentences)
        frame_scores = _estimate_frame_scores(frames, len(sentences))
        dominant_frame = max(frame_scores, key=frame_scores.get)
        tone = _detect_tone(text)

        # Pick representative sentences (top matches)
        key_sentences = []
        for f, sents in frames.items():
            key_sentences.extend(sents[:2])
        key_sentences = key_sentences[:5]

        result = {
            "dominant_frame": dominant_frame,
            "tone": tone,
            "frame_scores": frame_scores,
            "key_sentences": key_sentences,
        }

        metrics = {"runtime": round(time.time() - start, 3), "sentences_analyzed": len(sentences)}
        return {"success": True, "result": result, "metrics": metrics}

    except Exception as e:
        logger.exception(f"Framing analysis failed: {e}")
        return {"success": False, "result": {}, "metrics": {"error": str(e)}}
```

## 📁 `modules/greenwashing.py`

```python
"""
modules/greenwashing.py

Greenwashing detection module for the ESG Analytics & Explainability Suite.

Interface:
- init(config: dict) -> None
- run(text: str, meta: dict) -> dict

Purpose:
Detect potential greenwashing indicators such as vague claims, modal verbs ("aim", "strive", "commit"),
and absence of quantitative evidence. Combines:
- Rule-based heuristics (lexical and structural cues)
- Optional transformer-based classification model for fine-grained detection

Output structure:
{
  "success": true,
  "result": {
      "score": 0.72,
      "flags": ["vague commitment", "no quantitative data"],
      "highlights": ["We aim to be carbon neutral soon"]
  },
  "metrics": {
      "runtime": 1.23,
      "sentences_analyzed": 80
  }
}
"""

import re
import time
import logging
from typing import Dict, Any, List

logger = logging.getLogger("esg-space.greenwashing")

# Default transformer model (optional)
DEFAULT_MODEL = "cross-encoder/nli-roberta-base"

PIPELINE = None
DEVICE = "cpu"

def init(config: Dict[str, Any] = None):
    global PIPELINE, DEVICE
    cfg = config or {}
    model_name = cfg.get("model_name", DEFAULT_MODEL)

    try:
        import torch
        from transformers import pipeline

        DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
        PIPELINE = pipeline("text-classification", model=model_name, device=0 if DEVICE == "cuda" else -1)
        logger.info(f"Loaded greenwashing model {model_name} on {DEVICE}")
    except Exception as e:
        logger.warning(f"Could not load greenwashing model {model_name}: {e}. Using heuristic mode.")
        PIPELINE = None


# Lexical cues of greenwashing
VAGUE_PHRASES = [
    r"\b(aim|strive|endeavor|commit|seek|aspire)\b",
    r"\b(sustainable future|doing our part|as soon as possible)\b",
    r"\b(carbon neutral|eco[- ]?friendly|green initiative)\b",
]

QUANTITATIVE_PATTERN = r"\d+\s?(%|tons|tCO2|MWh|GWh|kg|USD|EUR)"


def _detect_vague_sentences(text: str) -> List[str]:
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    flagged = []
    for s in sentences:
        for pat in VAGUE_PHRASES:
            if re.search(pat, s, flags=re.IGNORECASE):
                flagged.append(s.strip())
                break
    return flagged


def _detect_lack_of_quantitative_data(text: str) -> bool:
    numeric_matches = re.findall(QUANTITATIVE_PATTERN, text, flags=re.IGNORECASE)
    return len(numeric_matches) == 0


def run(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    start_time = time.time()
    meta = meta or {}

    if not text or len(text.strip()) == 0:
        return {"success": False, "result": {}, "metrics": {"error": "empty_text"}}

    try:
        vague_sents = _detect_vague_sentences(text)
        no_data_flag = _detect_lack_of_quantitative_data(text)

        flags = []
        score = 0.0

        # Basic rule-based scoring
        if vague_sents:
            flags.append("vague commitment")
            score += 0.5
        if no_data_flag:
            flags.append("no quantitative data")
            score += 0.4

        # Optional transformer-based confidence adjustment
        if PIPELINE is not None:
            try:
                result = PIPELINE(text[:512])[0]
                label = result.get("label", "neutral").lower()
                conf = float(result.get("score", 0.0))
                if "contradiction" in label or "false" in label:
                    flags.append("potential contradiction in claims")
                    score += conf * 0.3
            except Exception as e:
                logger.warning(f"Greenwashing classifier failed: {e}")

        # Normalize score
        score = min(1.0, round(score, 3))

        metrics = {
            "runtime": time.time() - start_time,
            "sentences_analyzed": len(re.split(r'(?<=[.!?])\s+', text.strip())),
        }

        result = {
            "score": score,
            "flags": flags,
            "highlights": vague_sents[:5],
        }

        return {"success": True, "result": result, "metrics": metrics}

    except Exception as e:
        logger.exception(f"Greenwashing detection failed: {e}")
        return {"success": False, "result": {}, "metrics": {"error": str(e)}}
```

## 📁 `modules/knowledge_graph.py`

```python
"""
modules/knowledge_graph.py

Knowledge Graph Extraction Module for ESG Analytics & Explainability Suite.

Interface:
- init(config: dict) -> None
- run(text: str, meta: dict) -> dict

Purpose:
Extract entities and relationships from ESG-related text to form a structured
knowledge graph that captures sustainability concepts, actors, and interactions.

Capabilities:
- Named Entity Recognition (companies, sectors, organizations, metrics)
- Relation Extraction (verb-based syntactic triples)
- ESG concept classification (environment, social, governance tags)
- Graph construction (NetworkX)
- Optional Neo4j export and Plotly visualization

Output Example:
{
  "success": true,
  "result": {
      "triples": [
          ["Company A", "reduced", "CO2 emissions"],
          ["Company A", "invested_in", "solar projects"]
      ],
      "entities": ["Company A", "CO2 emissions", "solar projects"],
      "graph_html": "<div>...</div>"
  },
  "metrics": {"runtime": 1.8, "triples_found": 12}
}
"""

import re
import time
import logging
import networkx as nx
from typing import Dict, Any, List

logger = logging.getLogger("esg-space.knowledge_graph")

# Globals
NLP = None
RELATION_MODEL = None


def init(config: Dict[str, Any] = None):
    """Initialize NLP pipeline and relation model (if available)."""
    global NLP, RELATION_MODEL
    cfg = config or {}

    try:
        import spacy
        model_name = cfg.get("spacy_model", "en_core_web_sm")
        NLP = spacy.load(model_name, disable=["parser"])
        logger.info(f"Loaded spaCy model {model_name}")
    except Exception as e:
        logger.warning(f"Failed to load spaCy model: {e}. Using regex fallback.")
        NLP = None

    try:
        from transformers import pipeline
        RELATION_MODEL = pipeline(
            "text2text-generation",
            model=cfg.get("relation_model", "Babelscape/rebel-large"),
            tokenizer=cfg.get("relation_model", "Babelscape/rebel-large")
        )
        logger.info("Loaded REBEL relation extraction model.")
    except Exception as e:
        logger.warning(f"Failed to load relation extraction model: {e}")
        RELATION_MODEL = None


# -----------------------------------------------
# Core extraction logic
# -----------------------------------------------

def _simple_ner(text: str) -> List[str]:
    """Simple fallback entity extraction (regex-based)."""
    candidates = re.findall(r"\\b[A-Z][A-Za-z&\\-\\s]{2,}\\b", text)
    clean = list({c.strip() for c in candidates if len(c.strip()) > 3})
    return clean[:20]


def _extract_entities(text: str) -> List[str]:
    """NER via spaCy or fallback regex."""
    if NLP:
        try:
            doc = NLP(text)
            ents = [ent.text for ent in doc.ents if ent.label_ in ("ORG", "GPE", "PRODUCT", "FAC", "EVENT")]
            return list(set(ents))
        except Exception as e:
            logger.warning(f"spaCy NER failed: {e}")
    return _simple_ner(text)


def _extract_relations(text: str) -> List[List[str]]:
    """Relation extraction via REBEL or simple pattern-based fallback."""
    triples = []
    if RELATION_MODEL:
        try:
            res = RELATION_MODEL(text[:1024])
            if isinstance(res, list) and len(res) > 0:
                output = res[0].get("generated_text", "")
                # Parse REBEL-style triples (e.g., (subject|relation|object))
                pattern = re.findall(r"\\(.*?\\|.*?\\|.*?\\)", output)
                for t in pattern:
                    parts = t.strip("()").split("|")
                    if len(parts) == 3:
                        triples.append([p.strip() for p in parts])
        except Exception as e:
            logger.warning(f"Relation extraction failed: {e}")

    if not triples:
        # Fallback: subject-verb-object via simple regex
        sentences = re.split(r"(?<=[.!?])\\s+", text)
        for s in sentences:
            match = re.findall(r"([A-Z][A-Za-z&\\s]+?)\\s+(reduced|invested|achieved|announced|committed|implemented)\\s+(\\w+[\\s\\w]+)", s, re.IGNORECASE)
            for m in match:
                subj, rel, obj = m
                triples.append([subj.strip(), rel.lower(), obj.strip()])
    return triples


# -----------------------------------------------
# Graph construction and visualization
# -----------------------------------------------

def _build_graph(triples: List[List[str]]):
    """Create a NetworkX graph from triples."""
    G = nx.DiGraph()
    for s, r, o in triples:
        G.add_node(s, type="entity")
        G.add_node(o, type="entity")
        G.add_edge(s, o, relation=r)
    return G


def _graph_to_plotly_html(G):
    """Convert a NetworkX graph into an interactive Plotly visualization."""
    import plotly.graph_objects as go
    import numpy as np

    if len(G.nodes) == 0:
        return "<p>No graph data to display.</p>"

    pos = nx.spring_layout(G, k=0.5, iterations=50, seed=42)
    edges_x, edges_y = [], []
    for edge in G.edges():
        x0, y0 = pos[edge[0]]
        x1, y1 = pos[edge[1]]
        edges_x.extend([x0, x1, None])
        edges_y.extend([y0, y1, None])

    edge_trace = go.Scatter(
        x=edges_x,
        y=edges_y,
        line=dict(width=0.8, color="#888"),
        hoverinfo="none",
        mode="lines"
    )

    node_x, node_y, text = [], [], []
    for node in G.nodes():
        x, y = pos[node]
        node_x.append(x)
        node_y.append(y)
        text.append(node)

    node_trace = go.Scatter(
        x=node_x,
        y=node_y,
        mode="markers+text",
        text=text,
        textposition="top center",
        marker=dict(size=10, color="#4CAF50", line_width=1.5),
        hoverinfo="text"
    )

    fig = go.Figure(data=[edge_trace, node_trace])
    fig.update_layout(
        showlegend=False,
        hovermode="closest",
        margin=dict(b=20, l=5, r=5, t=40),
        title="ESG Knowledge Graph",
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
    )
    return fig.to_html(include_plotlyjs="cdn")


def _export_to_neo4j(G, uri="bolt://localhost:7687", user="neo4j", password="password"):
    """Optional: export the graph to Neo4j."""
    try:
        from neo4j import GraphDatabase
        driver = GraphDatabase.driver(uri, auth=(user, password))
        with driver.session() as session:
            session.run("MATCH (n) DETACH DELETE n")  # clean old data
            for s, o, data in G.edges(data=True):
                rel = data.get("relation", "RELATED_TO")
                session.run(
                    "MERGE (a:Entity {name:$a}) MERGE (b:Entity {name:$b}) MERGE (a)-[r:REL {type:$t}]->(b)",
                    a=s, b=o, t=rel
                )
        driver.close()
        logger.info("Knowledge graph exported to Neo4j successfully.")
    except Exception as e:
        logger.warning(f"Neo4j export failed: {e}")


# -----------------------------------------------
# Main runner
# -----------------------------------------------

def run(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    start = time.time()
    meta = meta or {}

    if not text or len(text.strip()) == 0:
        return {"success": False, "result": {}, "metrics": {"error": "empty_text"}}

    try:
        entities = _extract_entities(text)
        triples = _extract_relations(text)
        G = _build_graph(triples)
        html = _graph_to_plotly_html(G)

        if meta.get("export_neo4j", False):
            _export_to_neo4j(G, **meta.get("neo4j_config", {}))

        result = {
            "entities": entities,
            "triples": triples,
            "graph_html": html,
        }
        metrics = {"runtime": round(time.time() - start, 3), "triples_found": len(triples)}

        return {"success": True, "result": result, "metrics": metrics}
    except Exception as e:
        logger.exception(f"Knowledge graph run failed: {e}")
        return {"success": False, "result": {}, "metrics": {"error": str(e)}}
```

## 📁 `modules/scoring.py`

```python
"""
modules/scoring.py

ESG Scoring & Benchmarking Module for the ESG Analytics & Explainability Suite.

Interface:
- init(config: dict) -> None
- run(text: str, meta: dict) -> dict

Purpose:
This module estimates ESG performance scores (Environment, Social, Governance) from report text.
It blends rule-based keyword detection, sentiment signals, and optional transformer-based zero-shot
classification aligned with ESG criteria (GRI, SDG, SASB, etc.).

Output Example:
{
  "success": true,
  "result": {
      "esg_scores": {"environment": 0.72, "social": 0.61, "governance": 0.55},
      "overall_score": 0.63,
      "rationale": ["Strong climate and diversity coverage, weak governance detail"]
  },
  "metrics": {"runtime": 1.8, "sentences_analyzed": 100}
}
"""

import re
import time
import logging
import numpy as np
from typing import Dict, Any, List

logger = logging.getLogger("esg-space.scoring")

# Default model for zero-shot ESG category scoring
DEFAULT_MODEL = "facebook/bart-large-mnli"

PIPELINE = None
DEVICE = "cpu"

# ESG keyword sets (can be extended with GRI terms)
ESG_KEYWORDS = {
    "environment": ["climate", "emission", "renewable", "energy", "carbon", "waste", "biodiversity"],
    "social": ["diversity", "community", "employee", "safety", "inclusion", "training", "well-being"],
    "governance": ["board", "transparency", "ethics", "compliance", "policy", "oversight", "audit"],
}


def init(config: Dict[str, Any] = None):
    global PIPELINE, DEVICE
    cfg = config or {}
    model_name = cfg.get("model_name", DEFAULT_MODEL)

    try:
        import torch
        from transformers import pipeline

        DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
        PIPELINE = pipeline("zero-shot-classification", model=model_name, device=0 if DEVICE == "cuda" else -1)
        logger.info(f"Loaded ESG scoring model {model_name} on {DEVICE}")
    except Exception as e:
        logger.warning(f"Could not load ESG zero-shot model {model_name}: {e}. Using heuristic mode.")
        PIPELINE = None


def _keyword_score(text: str, keywords: List[str]) -> float:
    if not text:
        return 0.0
    count = sum(1 for kw in keywords if re.search(rf"\b{re.escape(kw)}\b", text, re.IGNORECASE))
    density = count / max(1, len(text.split()) / 200)  # normalize per 200 words
    return min(1.0, round(density, 3))


def run(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    start_time = time.time()
    meta = meta or {}

    if not text or len(text.strip()) == 0:
        return {"success": False, "result": {}, "metrics": {"error": "empty_text"}}

    try:
        # --- Heuristic scoring by keyword density ---
        env_score = _keyword_score(text, ESG_KEYWORDS["environment"])
        soc_score = _keyword_score(text, ESG_KEYWORDS["social"])
        gov_score = _keyword_score(text, ESG_KEYWORDS["governance"])

        esg_scores = {"environment": env_score, "social": soc_score, "governance": gov_score}

        # --- Optional zero-shot validation for robustness ---
        if PIPELINE is not None:
            try:
                candidate_labels = ["environmental sustainability", "social responsibility", "corporate governance"]
                result = PIPELINE(text[:512], candidate_labels=candidate_labels)
                for lbl, score in zip(result["labels"], result["scores"]):
                    if "environment" in lbl.lower():
                        esg_scores["environment"] = max(esg_scores["environment"], float(score))
                    elif "social" in lbl.lower():
                        esg_scores["social"] = max(esg_scores["social"], float(score))
                    elif "governance" in lbl.lower():
                        esg_scores["governance"] = max(esg_scores["governance"], float(score))
            except Exception as e:
                logger.warning(f"Zero-shot ESG classification failed: {e}")

        # --- Aggregate & interpret ---
        overall = round(float(np.mean(list(esg_scores.values()))), 3)

        # Provide rationale based on relative weights
        rationale = []
        if env_score > soc_score and env_score > gov_score:
            rationale.append("Strong environmental focus detected")
        if soc_score > 0.6:
            rationale.append("Solid social engagement content")
        if gov_score < 0.3:
            rationale.append("Governance topics appear underrepresented")
        if overall > 0.7:
            rationale.append("Overall high ESG alignment")
        elif overall < 0.4:
            rationale.append("Low explicit ESG coverage")

        result = {
            "esg_scores": esg_scores,
            "overall_score": overall,
            "rationale": rationale,
        }

        metrics = {
            "runtime": time.time() - start_time,
            "sentences_analyzed": len(re.split(r'(?<=[.!?])\s+', text.strip())),
        }

        return {"success": True, "result": result, "metrics": metrics}

    except Exception as e:
        logger.exception(f"ESG scoring failed: {e}")
        return {"success": False, "result": {}, "metrics": {"error": str(e)}}
```

## 📁 `modules/summarization.py`

```python
"""
modules/summarization.py

Summarization module for the ESG Analytics Space.

Interface expected by `app.py`:
- init(config: dict) -> None
- run(text: str, meta: dict) -> dict

Return structure from run():
{ "success": bool, "result": <object>, "metrics": { ... } }

Behavior:
- Loads a Hugging Face transformer summarization model lazily in init().
- Handles long documents by chunking (token-aware if tokenizer is available), producing
  chunk summaries and a final condensed summary.
- Returns a `summary` string and lightweight metrics (runtime, token counts, compression).

Notes:
- This starter tries to be robust on HF Spaces (CPU/GPU) and keeps memory use modest.
- Replace model name with a custom model in your `requirements.txt` / `model_card` when you
  want to pin a different summarizer.
"""

import time
import logging
from typing import Dict, Any

logger = logging.getLogger("esg-space.summarization")

# Default model (change to a smaller/faster model if needed)
DEFAULT_MODEL = "facebook/bart-large-cnn"
# DEFAULT_MODEL = "google/pegasus-xsum"  # alternative

# Keep chunk target in tokens (approx). We approximate tokens via tokenizer when available.
CHUNK_TOKEN_TARGET = 600
# Min chunk characters fallback
CHUNK_CHAR_TARGET = 3000

# Globals populated by init()
MODEL = None
PIPELINE = None
TOKENIZER = None
DEVICE = "cpu"


def init(config: Dict[str, Any] = None):
    """Initialize the summarization module and load the model.

    config can contain:
      - model_name: HF model id
      - device: 'cuda' or 'cpu' (auto-detected if omitted)
      - min_length / max_length: summarization kwargs
    """
    global MODEL, PIPELINE, TOKENIZER, DEVICE
    cfg = config or {}
    model_name = cfg.get("model_name", DEFAULT_MODEL)

    # Device selection: prefer CUDA if available
    try:
        import torch

        if torch.cuda.is_available():
            DEVICE = "cuda"
        else:
            DEVICE = "cpu"
    except Exception:
        DEVICE = "cpu"

    # Lazy import transformers to avoid slowing startup
    try:
        from transformers import pipeline, AutoTokenizer

        TOKENIZER = AutoTokenizer.from_pretrained(model_name)
        PIPELINE = pipeline(
            "summarization",
            model=model_name,
            tokenizer=TOKENIZER,
            device=0 if DEVICE == "cuda" else -1,
        )
        MODEL = model_name
        logger.info(f"Loaded summarization model {model_name} on {DEVICE}")
    except Exception as e:
        logger.exception(f"Failed to load summarization model {model_name}: {e}")
        # Leave PIPELINE as None; run() provides a graceful fallback
        PIPELINE = None


def _chunk_text_by_tokens(text: str, tokenizer, target_tokens: int = CHUNK_TOKEN_TARGET):
    """Yield text chunks sized approximately by token count using the provided tokenizer.
    Falls back to character-based chunking if tokenizer is not available."""
    if not text:
        return

    if tokenizer is None:
        # Simple character-based chunking
        for i in range(0, len(text), CHUNK_CHAR_TARGET):
            yield text[i : i + CHUNK_CHAR_TARGET]
        return

    # Use tokenizer to approximate token counts
    toks = tokenizer(text, return_length=True, truncation=False)
    if "input_ids" not in toks:
        # Fallback
        for i in range(0, len(text), CHUNK_CHAR_TARGET):
            yield text[i : i + CHUNK_CHAR_TARGET]
        return

    # When tokenizer encodes whole text as input_ids list
    input_ids = toks["input_ids"]
    # If tokenizer returns nested structure (some tokenizers do), flatten
    if isinstance(input_ids[0], list):
        # assume tokenizer split into segments; join the token ids
        input_ids = [t for seg in input_ids for t in seg]

    # naive approach: split by approximate tokens using tokenizer.encode
    cur_chars = []
    cur_tokens = 0
    current = []
    # We'll iterate sentences by splitting on newline/period boundaries for reasonable splits
    import re

    sentences = re.split(r"(?<=[\.\n])\s+", text)
    for s in sentences:
        if not s:
            continue
        tok_len = len(tokenizer.tokenize(s))
        if cur_tokens + tok_len > target_tokens and cur_tokens > 0:
            yield " ".join(current)
            current = [s]
            cur_tokens = tok_len
        else:
            current.append(s)
            cur_tokens += tok_len

    if current:
        yield " ".join(current)


def run(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    """Run the summarization module on the provided text.

    Returns a dict with keys: success, result, metrics
    result: { 'summary': <str>, 'by_chunk': [ ... ] }
    metrics: { runtime, input_chars, summary_chars, compression_ratio }
    """
    start_time = time.time()
    meta = meta or {}

    if not text or not isinstance(text, str) or len(text.strip()) == 0:
        return {"success": False, "result": {}, "metrics": {"error": "empty_text"}}

    try:
        chunks = list(_chunk_text_by_tokens(text, TOKENIZER, CHUNK_TOKEN_TARGET))
        if not chunks:
            chunks = [text]

        chunk_summaries = []
        # Summarize each chunk
        for c in chunks:
            # Respect runtime and fallback to simple truncate if no model
            if PIPELINE is None:
                # naive fallback: take first N characters
                s = c[:CHUNK_CHAR_TARGET // 4]
                chunk_summaries.append({"chunk_summary": s, "source_len": len(c)})
                continue

            # Prepare kwargs (can be extended via meta)
            min_len = meta.get("min_length", 60)
            max_len = meta.get("max_length", 200)
            # The pipeline may throw on extremely short chunks; guard it
            try:
                res = PIPELINE(c, max_length=max_len, min_length=min_len, do_sample=False)
                if isinstance(res, list) and len(res) > 0 and "summary_text" in res[0]:
                    s = res[0]["summary_text"]
                elif isinstance(res, list) and len(res) > 0 and "generated_text" in res[0]:
                    s = res[0]["generated_text"]
                else:
                    # Fallback
                    s = str(res)
            except Exception as e:
                logger.warning(f"Summarization pipeline failed on a chunk: {e}")
                # Fallback to truncation
                s = c[: CHUNK_CHAR_TARGET // 4]

            chunk_summaries.append({"chunk_summary": s, "source_len": len(c)})

        # If we have multiple chunk summaries, create a final pass to condense
        if len(chunk_summaries) > 1 and PIPELINE is not None:
            intermediate = "\n\n".join([c["chunk_summary"] for c in chunk_summaries])
            try:
                final_res = PIPELINE(intermediate, max_length=300, min_length=80, do_sample=False)
                final_summary = final_res[0].get("summary_text") if isinstance(final_res, list) and final_res else intermediate
            except Exception as e:
                logger.warning(f"Final summarization pass failed: {e}")
                final_summary = intermediate
        else:
            final_summary = chunk_summaries[0]["chunk_summary"]

        end_time = time.time()
        metrics = {
            "runtime": end_time - start_time,
            "input_chars": len(text),
            "summary_chars": len(final_summary),
            "compression_ratio": round(len(final_summary) / max(1, len(text)), 6),
            "chunks": len(chunk_summaries),
        }

        result = {"summary": final_summary, "by_chunk": chunk_summaries}
        return {"success": True, "result": result, "metrics": metrics}

    except Exception as e:
        logger.exception(f"Summarization run failed: {e}")
        return {"success": False, "result": {}, "metrics": {"error": str(e)}}
```

## 📁 `modules/topic_modeling.py`

```python
"""
modules/topic_modeling.py

Topic modeling module for the ESG Analytics & Explainability Suite.

Interface:
- init(config: dict) -> None
- run(text: str, meta: dict) -> dict

Purpose:
Extracts latent ESG themes (e.g., “climate risk”, “diversity inclusion”, “supply chain responsibility”)
from corporate ESG reports. Uses BERTopic for deep topic modeling; falls back to TF-IDF + clustering
if BERTopic is unavailable.

Output Example:
{
  "success": true,
  "result": {
      "topics": ["climate action", "energy transition", "board diversity"],
      "topic_info": [
          {"topic": "climate action", "count": 45},
          {"topic": "diversity inclusion", "count": 32}
      ]
  },
  "metrics": {"runtime": 2.8, "num_topics": 5}
}
"""

import time
import logging
import re
from typing import Dict, Any, List

logger = logging.getLogger("esg-space.topic_modeling")

MODEL = None
USE_FALLBACK = False


def init(config: Dict[str, Any] = None):
    """Initialize the BERTopic model or prepare fallback components."""
    global MODEL, USE_FALLBACK
    cfg = config or {}

    try:
        from bertopic import BERTopic
        from sentence_transformers import SentenceTransformer

        embed_model = SentenceTransformer(cfg.get("embedding_model", "all-MiniLM-L6-v2"))
        MODEL = BERTopic(embedding_model=embed_model, verbose=False, min_topic_size=5)
        USE_FALLBACK = False
        logger.info("BERTopic model initialized successfully.")
    except Exception as e:
        logger.warning(f"BERTopic initialization failed: {e}. Falling back to TF-IDF clustering.")
        USE_FALLBACK = True


def _split_sentences(text: str) -> List[str]:
    sentences = re.split(r"(?<=[.!?])\\s+", text.strip())
    return [s for s in sentences if len(s.split()) > 4]


def _fallback_topic_modeling(sentences: List[str]) -> Dict[str, Any]:
    """Fallback TF-IDF + KMeans topic clustering."""
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.cluster import KMeans
    import numpy as np

    try:
        tfidf = TfidfVectorizer(max_features=1000, stop_words="english")
        X = tfidf.fit_transform(sentences)
        n_clusters = max(2, min(8, X.shape[0] // 10))
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init="auto")
        labels = kmeans.fit_predict(X)
        clusters = {}
        for sent, label in zip(sentences, labels):
            clusters.setdefault(label, []).append(sent)

        topics = []
        for label, sents in clusters.items():
            joined = " ".join(sents)
            top_terms = np.array(tfidf.get_feature_names_out())[np.argsort(-X[labels == label].sum(axis=0).A1)[:5]]
            topics.append(" ".join(top_terms))

        topic_info = [{"topic": t, "count": len(clusters[i])} for i, t in enumerate(topics)]
        return {"topics": topics, "topic_info": topic_info}
    except Exception as e:
        logger.warning(f"Fallback topic modeling failed: {e}")
        return {"topics": ["general ESG"], "topic_info": [{"topic": "general ESG", "count": len(sentences)}]}


def run(text: str, meta: Dict[str, Any] = None) -> Dict[str, Any]:
    start_time = time.time()
    meta = meta or {}

    if not text or len(text.strip()) == 0:
        return {"success": False, "result": {}, "metrics": {"error": "empty_text"}}

    try:
        sentences = _split_sentences(text)

        if not sentences:
            return {"success": True, "result": {"topics": ["general ESG"], "topic_info": []}, "metrics": {"runtime": 0}}

        if not USE_FALLBACK:
            try:
                topics, probs = MODEL.fit_transform(sentences)
                topic_info = MODEL.get_topic_info()
                topic_names = [
                    str(row["Name"]).replace("_", " ") for _, row in topic_info.head(5).iterrows()
                ]
                result = {
                    "topics": topic_names,
                    "topic_info": topic_info[["Name", "Count"]].head(10).to_dict("records"),
                }
            except Exception as e:
                logger.warning(f"BERTopic modeling failed: {e}, using fallback.")
                result = _fallback_topic_modeling(sentences)
        else:
            result = _fallback_topic_modeling(sentences)

        metrics = {
            "runtime": round(time.time() - start_time, 3),
            "num_topics": len(result.get("topics", [])),
        }
        return {"success": True, "result": result, "metrics": metrics}

    except Exception as e:
        logger.exception(f"Topic modeling run failed: {e}")
        return {"success": False, "result": {}, "metrics": {"error": str(e)}}
```

## 📁 `requirements.txt`

```
# requirements.txt for ESG Analytics & Explainability Suite
# Designed for Hugging Face Spaces deployment (CPU or small GPU runtime)

# Core frameworks
gradio==3.50.2
pandas>=2.0.0
numpy>=1.24.0
scikit-learn>=1.3.0
plotly>=5.15.0
altair>=5.0.0

# NLP and Transformers
transformers>=4.37.0
torch>=2.0.0
sentence-transformers>=2.2.2
bertopic>=0.15.0
spacy>=3.7.0
textblob>=0.17.1

# Explainability & Visualization
shap>=0.44.0
lime>=0.2.0.1

# PDF & OCR Utilities
pypdf2>=3.0.1
pdfminer.six>=20221105
pytesseract>=0.3.10
pillow>=10.0.0

# Web & API
tqdm>=4.66.1
requests>=2.31.0
beautifulsoup4>=4.12.2

# Optional (use for embedding similarity, RAG, etc.)
faiss-cpu>=1.7.4
sentencepiece>=0.1.99

# Ensure compatibility
huggingface-hub>=0.20.0
openai>=1.6.0

# Local testing
pytest>=8.0.0
black>=24.1.1
```

## 📁 `utils/metrics.py`

```python
"""
utils/metrics.py

Unified Metrics & Evaluation Utility for the ESG Analytics & Explainability Suite.

Purpose:
Compute cross-module analytical metrics combining:
- ESG scoring
- Sentiment and framing tone
- Greenwashing risk
- Fact-check alignment
- Cross-source consistency
- Topic diversity
- Knowledge graph connectivity

Provides composite indexes and structured summaries for visualization
and longitudinal tracking.

Output Example:
{
  "esg_summary": {"environment": 0.72, "social": 0.65, "governance": 0.55},
  "risk_scores": {"greenwashing": 0.41, "alignment_gap": 0.28},
  "consistency_index": 0.77,
  "communication_profile": {"tone": "optimistic", "frame": "leadership"},
  "graph_metrics": {"entities": 24, "edges": 36, "density": 0.12}
}
"""

import numpy as np
import logging
from typing import Dict, Any, List

logger = logging.getLogger("esg-space.metrics")


# --------------------------------------------------
# ESG Consistency and Risk Metrics
# --------------------------------------------------

def compute_esg_consistency(esg_scores: Dict[str, float], absa_results: List[Dict[str, Any]]) -> float:
    """
    Compute ESG consistency index — how aligned sentiment is with quantitative ESG scores.
    """
    if not esg_scores or not absa_results:
        return 0.0

    mapping = {"positive": 1, "neutral": 0, "negative": -1}
    sentiments = [mapping.get(a["sentiment"], 0) for a in absa_results]
    esg_mean = np.mean(list(esg_scores.values()))
    sent_mean = np.mean(sentiments) if sentiments else 0.0
    consistency = 1 - abs(esg_mean - ((sent_mean + 1) / 2))  # normalize sentiment to [0,1]
    return round(float(consistency), 3)


def compute_alignment_gap(cross_source_result: Dict[str, Any]) -> float:
    """
    Measure the alignment gap between corporate report tone and external sentiment.
    """
    if not cross_source_result:
        return 0.5
    tone_diff = cross_source_result.get("tone_difference", 0.5)
    return round(min(1.0, 1 - tone_diff), 3)


def compute_greenwashing_risk(greenwashing_result: Dict[str, Any]) -> float:
    """
    Risk index (0–1): higher means higher likelihood of greenwashing.
    """
    if not greenwashing_result:
        return 0.0
    return round(float(greenwashing_result.get("score", 0.0)), 3)


def compute_topic_diversity(topic_info: List[Dict[str, Any]]) -> float:
    """
    Diversity of ESG topics (normalized Shannon entropy).
    """
    if not topic_info:
        return 0.0
    counts = np.array([t.get("Count", t.get("count", 1)) for t in topic_info])
    p = counts / counts.sum()
    entropy = -np.sum(p * np.log2(p + 1e-9))
    return round(entropy / np.log2(len(counts)), 3) if len(counts) > 1 else 0.0


def compute_graph_density(graph_result: Dict[str, Any]) -> float:
    """
    Compute knowledge graph density = edges / possible edges.
    """
    try:
        triples = graph_result.get("triples", [])
        entities = set()
        for s, r, o in triples:
            entities.add(s)
            entities.add(o)
        n = len(entities)
        if n <= 1:
            return 0.0
        edges = len(triples)
        density = edges / (n * (n - 1))
        return round(float(density), 3)
    except Exception as e:
        logger.warning(f"Graph density computation failed: {e}")
        return 0.0


# --------------------------------------------------
# Communication Tone and Framing
# --------------------------------------------------

def summarize_communication_profile(framing_result: Dict[str, Any]) -> Dict[str, str]:
    """
    Extract communication tone and framing from framing analysis.
    """
    if not framing_result:
        return {"tone": "neutral", "frame": "none"}
    tone = framing_result.get("tone", "neutral")
    frame = framing_result.get("dominant_frame", "none")
    return {"tone": tone, "frame": frame}


# --------------------------------------------------
# Aggregate Dashboard Summary
# --------------------------------------------------

def aggregate_metrics(
    esg_scores: Dict[str, float] = None,
    absa_results: List[Dict[str, Any]] = None,
    topic_info: List[Dict[str, Any]] = None,
    cross_source_result: Dict[str, Any] = None,
    greenwashing_result: Dict[str, Any] = None,
    framing_result: Dict[str, Any] = None,
    graph_result: Dict[str, Any] = None
) -> Dict[str, Any]:
    """
    Aggregate all module outputs into a unified metrics dictionary.
    """
    try:
        consistency_index = compute_esg_consistency(esg_scores or {}, absa_results or [])
        alignment_gap = compute_alignment_gap((cross_source_result or {}))
        greenwashing_risk = compute_greenwashing_risk((greenwashing_result or {}))
        topic_diversity = compute_topic_diversity(topic_info or [])
        graph_density = compute_graph_density((graph_result or {}))
        communication_profile = summarize_communication_profile((framing_result or {}))

        composite_esg_risk = round(
            np.mean([1 - consistency_index, greenwashing_risk, 1 - alignment_gap]), 3
        )

        result = {
            "esg_summary": esg_scores or {},
            "risk_scores": {
                "greenwashing": greenwashing_risk,
                "alignment_gap": 1 - alignment_gap,
                "composite_risk": composite_esg_risk,
            },
            "consistency_index": consistency_index,
            "topic_diversity": topic_diversity,
            "graph_metrics": {
                "density": graph_density,
                "edges": len(graph_result.get("triples", [])) if graph_result else 0,
                "entities": len(set([e for t in graph_result.get("triples", []) for e in t])) if graph_result else 0,
            },
            "communication_profile": communication_profile,
        }

        return {"success": True, "result": result}
    except Exception as e:
        logger.exception(f"Metrics aggregation failed: {e}")
        return {"success": False, "result": {"error": str(e)}}
```

## 📁 `utils/preprocess.py`

```python
"""
utils/preprocess.py

Text sanitization and structural preprocessing for ESG report analysis.

Responsibilities:
- Clean and normalize extracted ESG report text.
- Identify and separate tables, figures, and image captions.
- Segment the text into thematic sections (e.g., Environment, Social, Governance).
- Optionally extract metadata like years, company names, or quantitative indicators.

Assumes: The input is already extracted plain text (from PDF/OCR or API).

Returns: A structured dictionary:
{
  "clean_text": "...",
  "sections": {"environment": "...", "social": "...", "governance": "..."},
  "tables": ["Revenue 2018 | 2019 | ...", ...],
  "images": ["Figure 1: Sustainability roadmap", ...],
  "metadata": {"years": [2020, 2021], "companies": ["Tesla"], "units": ["CO2", "MWh"]}
}
"""

import re
import logging
from typing import Dict, List

logger = logging.getLogger("esg-space.preprocess")


def sanitize_text(raw_text: str) -> str:
    """
    Basic sanitization:
    - Remove extra newlines, page numbers, and repetitive headers.
    - Replace multiple spaces.
    - Normalize bullet points and dashes.
    """
    if not raw_text or not isinstance(raw_text, str):
        return ""

    text = raw_text

    # Remove page numbers like "Page 1 of 100", "p. 12", etc.
    text = re.sub(r"Page\\s?\\d+\\s?(of\\s?\\d+)?", "", text, flags=re.IGNORECASE)
    text = re.sub(r"\\bp\\.\\s?\\d+\\b", "", text)

    # Remove repeated headers or footers (simple heuristic)
    lines = text.splitlines()
    cleaned_lines = []
    seen_lines = set()
    for line in lines:
        l = line.strip()
        if len(l) < 3:
            continue
        # skip headers repeated more than 3 times
        if l in seen_lines:
            continue
        seen_lines.add(l)
        cleaned_lines.append(l)
    text = "\n".join(cleaned_lines)

    # Normalize whitespace
    text = re.sub(r"\\s{2,}", " ", text)
    text = re.sub(r"\\n{2,}", "\\n", text)

    # Normalize bullets/dashes
    text = re.sub(r"[•·–—−]", "-", text)
    text = re.sub(r"-\\s?-", "-", text)

    # Remove random URLs or file paths
    text = re.sub(r"http\\S+", "", text)
    text = re.sub(r"[A-Za-z]:\\\\[^\\s]+", "", text)

    return text.strip()


def extract_tables_and_images(text: str) -> Dict[str, List[str]]:
    """
    Extract candidate tables and image captions from text using regex and formatting patterns.
    - Tables often have vertical bars, commas, tabs, or numeric grids.
    - Figures/captions start with 'Figure', 'Chart', or 'Image'.
    """
    tables, images = [], []

    lines = text.splitlines()
    for line in lines:
        # Likely a table if it contains tab, '|' or multiple numbers
        if re.search(r"[\\t\\|]", line) or len(re.findall(r"\\d{2,}", line)) >= 3:
            tables.append(line.strip())
        # Detect figure or chart
        elif re.match(r"^(Figure|Chart|Image)\\s?\\d+[:\\-\\s]", line.strip(), re.IGNORECASE):
            images.append(line.strip())

    # Remove these lines from main text for cleaner NLP
    for line in tables + images:
        text = text.replace(line, "")

    return {"text_wo_media": text, "tables": tables, "images": images}


def segment_sections(clean_text: str) -> Dict[str, str]:
    """
    Segment ESG text into core categories by detecting headings.
    """
    sections = {"environment": "", "social": "", "governance": ""}

    # Simple section header detection (can be replaced with ML classifier)
    pattern_env = re.compile(r"(?i)(environmental|climate|energy|emission|carbon)")
    pattern_soc = re.compile(r"(?i)(social|community|employee|diversity|human rights)")
    pattern_gov = re.compile(r"(?i)(governance|board|ethics|transparency|risk management)")

    current_key = None
    buffer = []

    for line in clean_text.splitlines():
        if pattern_env.search(line):
            if current_key and buffer:
                sections[current_key] += "\n".join(buffer)
            current_key = "environment"
            buffer = [line]
        elif pattern_soc.search(line):
            if current_key and buffer:
                sections[current_key] += "\n".join(buffer)
            current_key = "social"
            buffer = [line]
        elif pattern_gov.search(line):
            if current_key and buffer:
                sections[current_key] += "\n".join(buffer)
            current_key = "governance"
            buffer = [line]
        else:
            buffer.append(line)

    if current_key and buffer:
        sections[current_key] += "\n".join(buffer)

    return sections


def extract_metadata(text: str) -> Dict[str, List]:
    """
    Extract simple metadata: years, companies, units.
    """
    years = sorted(set(re.findall(r"(19|20)\\d{2}", text)))
    units = re.findall(r"\\b(kg|tons?|tCO2e|MWh|GWh|liters?|USD|EUR|%)\\b", text, flags=re.IGNORECASE)

    # Company name heuristic: uppercase words longer than 3 chars
    candidates = re.findall(r"\\b[A-Z][A-Z\\s&]{3,}\\b", text)
    companies = sorted(set(c.strip() for c in candidates if len(c.strip()) > 3))

    return {"years": years, "companies": companies, "units": list(set(units))}


def preprocess_text(raw_text: str) -> Dict[str, any]:
    """
    Full preprocessing pipeline:
    1. Sanitize text.
    2. Extract tables/images.
    3. Segment into ESG sections.
    4. Extract metadata.
    """
    clean_text = sanitize_text(raw_text)
    media_split = extract_tables_and_images(clean_text)
    sections = segment_sections(media_split["text_wo_media"])
    metadata = extract_metadata(clean_text)

    return {
        "clean_text": clean_text,
        "sections": sections,
        "tables": media_split["tables"],
        "images": media_split["images"],
        "metadata": metadata,
    }


if __name__ == "__main__":
    # Example usage
    sample_text = '''
    Figure 1: Sustainability performance 2022
    ENVIRONMENTAL IMPACT
    CO2 emissions reduced by 25% since 2021.
    Table: Energy use (MWh) | 2020 | 2021 | 2022
    SOCIAL RESPONSIBILITY
    Diversity initiatives improved employee engagement.
    GOVERNANCE STRUCTURE
    Board composition updated.
    '''
    res = preprocess_text(sample_text)
    from pprint import pprint
    pprint(res)
```

## 📁 `utils/visualization.py`

```python
"""
utils/visualization.py

Visualization utilities for the ESG Analytics & Explainability Suite.

Functions:
- plot_esg_scores(esg_scores)
- plot_topic_distribution(topic_info)
- plot_sentiment_heatmap(aspects)
- plot_greenwashing_flags(flags, score)
- render_fact_check_results(claims)

Uses Plotly for interactive visualizations (works seamlessly in Hugging Face Spaces).
"""

import json
import logging
import plotly.graph_objects as go
import plotly.express as px
from typing import List, Dict

logger = logging.getLogger("esg-space.visualization")


# -----------------------------
# ESG Score Visualizations
# -----------------------------

def plot_esg_scores(esg_scores: Dict[str, float]):
    """
    Create a radar chart for ESG scores.
    """
    try:
        categories = list(esg_scores.keys())
        values = list(esg_scores.values())
        values += values[:1]  # close loop for radar

        fig = go.Figure(
            data=[
                go.Scatterpolar(
                    r=values,
                    theta=categories + [categories[0]],
                    fill="toself",
                    name="ESG Scores",
                )
            ]
        )
        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 1]),
            ),
            showlegend=False,
            title="ESG Score Radar Chart",
        )
        return fig.to_html(include_plotlyjs="cdn")
    except Exception as e:
        logger.warning(f"Failed to plot ESG scores: {e}")
        return "<p>Error plotting ESG scores.</p>"


def plot_esg_bar(esg_scores: Dict[str, float]):
    """
    Simple bar chart for ESG scores.
    """
    try:
        fig = px.bar(
            x=list(esg_scores.keys()),
            y=list(esg_scores.values()),
            title="ESG Component Scores",
            labels={"x": "Category", "y": "Score"},
            text=[f"{v:.2f}" for v in esg_scores.values()],
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(yaxis=dict(range=[0, 1]))
        return fig.to_html(include_plotlyjs="cdn")
    except Exception as e:
        logger.warning(f"Failed to plot ESG bar chart: {e}")
        return "<p>Error plotting ESG bar chart.</p>"


# -----------------------------
# Topic Modeling Visualizations
# -----------------------------

def plot_topic_distribution(topic_info: List[Dict[str, any]]):
    """
    Plot topic distribution (frequency of each topic).
    """
    try:
        if not topic_info:
            return "<p>No topics available to visualize.</p>"

        df = {
            "Topic": [t.get("Name", t.get("topic", "Unknown")) for t in topic_info],
            "Count": [t.get("Count", t.get("count", 0)) for t in topic_info],
        }

        fig = px.bar(
            x=df["Topic"],
            y=df["Count"],
            title="Topic Frequency Distribution",
            labels={"x": "Topic", "y": "Mentions"},
        )
        fig.update_layout(xaxis_tickangle=35)
        return fig.to_html(include_plotlyjs="cdn")
    except Exception as e:
        logger.warning(f"Failed to plot topic distribution: {e}")
        return "<p>Error plotting topic distribution.</p>"


# -----------------------------
# Sentiment & Greenwashing
# -----------------------------

def plot_sentiment_heatmap(aspects: List[Dict[str, any]]):
    """
    Visualize sentiment per ESG aspect as a heatmap.
    """
    try:
        import pandas as pd

        df = pd.DataFrame(aspects)
        if "aspect" not in df.columns or "sentiment" not in df.columns:
            return "<p>No sentiment data available.</p>"

        # Assign numerical sentiment scores
        mapping = {"positive": 1, "neutral": 0, "negative": -1}
        df["sentiment_score"] = df["sentiment"].map(mapping).fillna(0)

        fig = px.imshow(
            [df["sentiment_score"].tolist()],
            color_continuous_scale=["red", "gray", "green"],
            x=df["aspect"].tolist(),
            y=["Sentiment"],
            zmin=-1,
            zmax=1,
            title="Aspect-Based Sentiment Map",
        )
        return fig.to_html(include_plotlyjs="cdn")
    except Exception as e:
        logger.warning(f"Failed to plot sentiment heatmap: {e}")
        return "<p>Error plotting sentiment heatmap.</p>"


def plot_greenwashing_flags(flags: List[str], score: float):
    """
    Display greenwashing flags with severity visualization.
    """
    try:
        color = "red" if score > 0.7 else "orange" if score > 0.4 else "green"
        items = "".join([f"<li>{flag}</li>" for flag in flags])
        html = f"""
        <div style="padding:10px;border-radius:10px;background-color:{color};color:white;">
          <h3>Greenwashing Risk Score: {score:.2f}</h3>
          <ul>{items}</ul>
        </div>
        """
        return html
    except Exception as e:
        logger.warning(f"Failed to visualize greenwashing flags: {e}")
        return "<p>Error rendering greenwashing risk.</p>"


# -----------------------------
# Fact Checking Visualization
# -----------------------------

def render_fact_check_results(claims: List[Dict[str, any]]):
    """
    Render claims and their verification results as HTML.
    """
    if not claims:
        return "<p>No claims extracted for verification.</p>"

    sections = []
    for c in claims:
        claim_html = f"<p><strong>Claim:</strong> {c.get('claim')}</p>"
        status = c.get("status", "Unknown")
        color = {
            "SUPPORTED": "green",
            "CONTRADICTED": "red",
            "INCONCLUSIVE": "orange",
            "NO_EVIDENCE": "gray",
        }.get(status, "gray")
        claim_html += f"<p>Status: <span style='color:{color};font-weight:bold;'>{status}</span></p>"

        # Add evidence snippets
        ev_html = ""
        for ev in c.get("evidence", [])[:3]:
            ev_html += f"<blockquote style='margin-left:20px;font-size:0.9em;color:#555;'>{ev.get('evidence_text')}</blockquote>"
        sections.append(f"<div style='border-left:5px solid {color};padding-left:10px;margin-bottom:15px;'>{claim_html}{ev_html}</div>")

    return "<div>" + "".join(sections) + "</div>"


# -----------------------------
# Combined Dashboard Utility
# -----------------------------

def build_combined_dashboard(esg_scores=None, topic_info=None, aspects=None, flags=None, score=None, claims=None):
    """
    Build a combined HTML view integrating key visualizations.
    """
    parts = []
    if esg_scores:
        parts.append("<h2>ESG Scores</h2>")
        parts.append(plot_esg_bar(esg_scores))
        parts.append(plot_esg_scores(esg_scores))
    if topic_info:
        parts.append("<h2>Topic Overview</h2>")
        parts.append(plot_topic_distribution(topic_info))
    if aspects:
        parts.append("<h2>Aspect-Based Sentiment</h2>")
        parts.append(plot_sentiment_heatmap(aspects))
    if flags:
        parts.append("<h2>Greenwashing Indicators</h2>")
        parts.append(plot_greenwashing_flags(flags, score or 0))
    if claims:
        parts.append("<h2>Fact Checking Results</h2>")
        parts.append(render_fact_check_results(claims))

    return "<div style='font-family:Inter, system-ui;'>" + "".join(parts) + "</div>"
```
