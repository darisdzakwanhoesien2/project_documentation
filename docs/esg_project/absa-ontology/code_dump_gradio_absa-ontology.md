# 📦 Full Code Dump — `esg_project/absa-ontology`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
---
title: Absa Ontology
emoji: 🔥
colorFrom: yellow
colorTo: blue
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
pinned: false
---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference
```

## 📁 `app.py`

```python
# app.py
# -*- coding: utf-8 -*-
"""
Top-level Gradio app for ESG ABSA (Rule-based | Classical ML | Deep | Hybrid++ | Explainability)

Expect directory layout:
  ./app.py
  ./core/
      __init__.py
      utils.py
      lexicons.py
      rule_based.py
      classical_ml.py
      deep_model.py
      hybrid_model.py
      explainability.py
      app_state.py    # small dict wrapper (see notes below)
"""

import os
import tempfile
import traceback

import gradio as gr
import pandas as pd

# Try to import core modules; provide helpful error if missing
try:
    from core.utils import parse_document, safe_plot
    from core.rule_based import run_rule_based, explain_rule_based_sentence
    from core.classical_ml import run_classical_ml, explain_classical_sentence
    from core.deep_model import run_deep_learning, explain_deep_sentence, plot_attention_plotly
    from core.hybrid_model import run_hierarchical_hybrid, explain_hybrid_sentence, plot_ontology_scatter
    from core.explainability import compare_explain, explain_sentence_across_models, plot_consistency_summary
    from core.app_state import app_state
except Exception as e:
    raise ImportError(f"Failed to import core modules. Make sure core/ package exists and contains the modules. Error: {e}")

EXAMPLE_TEXT = """## TANTANGAN DAN RESPONS TERHADAP ISU KEBERLANJUTAN
The ban on corn imports pushed us to become more self-sufficient by using locally sourced raw materials. Partnerships with local farmers became vital to secure supply and reduce reliance on international markets.
"""

def _safe_call(fn, *args, fallback=(None, pd.DataFrame(), None)):
    """
    Helper to call model functions safely and return consistent outputs.
    fallback default should match (csv_path, df, fig, ...) shape expected by callers.
    """
    try:
        return fn(*args)
    except Exception as e:
        traceback.print_exc()
        # return reasonable fallback shaped to caller expected outputs
        return fallback

# ---------------------------
# Gradio app UI
# ---------------------------
with gr.Blocks(title="ESG ABSA – Unified Explainability Dashboard (CPU-friendly demo)") as demo:
    gr.Markdown("# 🌱 ESG ABSA — Unified (Rule-based • Classical • Deep • Hybrid++)")
    gr.Markdown("Paste an ESG section or full report (headers `## ...` supported). Run any tab to produce CSV, preview and visualizations. Use Explainability tab to compare results across models.")

    # Tab 1: Rule-based
    with gr.Tab("1) Rule-based"):
        t1 = gr.Textbox(lines=14, value=EXAMPLE_TEXT, label="Input Text")
        r1_btn = gr.Button("Run Rule-based")
        r1_file = gr.File(label="Download CSV")
        r1_df = gr.DataFrame(label="Preview (Rule-based)", interactive=False)
        r1_plot = gr.Plot(label="Visualization")
        r1_expl = gr.DataFrame(label="Per-sentence Rule Explanations", interactive=False)

        def _run_rule(text):
            csv, df, fig = run_rule_based(text)
            # explanation column
            df2 = df.copy()
            df2["Rule_Explanation"] = df2["Sentence_Text"].apply(lambda t: "; ".join(explain_rule_based_sentence(t)))
            app_state["last_sentences"] = df2
            return csv, df2, fig, df2[["Sentence_ID", "Rule_Explanation"]]

        r1_btn.click(fn=_run_rule, inputs=t1, outputs=[r1_file, r1_df, r1_plot, r1_expl])

    # Tab 2: Classical ML
    with gr.Tab("2) Classical ML"):
        t2 = gr.Textbox(lines=14, value=EXAMPLE_TEXT, label="Input Text")
        r2_btn = gr.Button("Run Classical ML")
        r2_file = gr.File(label="Download CSV")
        r2_df = gr.DataFrame(label="Validation Predictions", interactive=False)
        r2_plot = gr.Plot(label="Visualization")
        r2_coef_sent = gr.DataFrame(label="Global Coefficients (Sentiment)", interactive=False)
        r2_coef_aspect = gr.DataFrame(label="Global Coefficients (Aspect)", interactive=False)

        def _run_classical(text):
            csv, out, fig, coef_s, coef_a = run_classical_ml(text)
            # update last_sentences for dashboard (prefer df_val)
            if app_state.get("classical") and app_state["classical"].get("df_val") is not None:
                app_state["last_sentences"] = app_state["classical"]["df_val"]
            return csv, out, fig, coef_s, coef_a

        r2_btn.click(fn=_run_classical, inputs=t2, outputs=[r2_file, r2_df, r2_plot, r2_coef_sent, r2_coef_aspect])
        # optional initial load for convenience
        demo.load(fn=_run_classical, inputs=[t2], outputs=[r2_file, r2_df, r2_plot, r2_coef_sent, r2_coef_aspect])

    # Tab 3: Deep Learning
    with gr.Tab("3) Deep Learning (mBERT demo)"):
        t3 = gr.Textbox(lines=14, value=EXAMPLE_TEXT, label="Input Text")
        e3 = gr.Slider(1, 2, value=1, step=1, label="Epochs (light demo)")
        r3_btn = gr.Button("Train & Predict (mBERT)")
        r3_file = gr.File(label="Download CSV")
        r3_df = gr.DataFrame(label="Predictions", interactive=False)
        r3_plot = gr.Plot(label="Visualization")
        r3_interp = gr.DataFrame(label="Interpretability (tokens)", interactive=False)

        def _run_deep(text, epochs):
            csv, df, fig, interp = run_deep_learning(text, epochs)
            if app_state.get("deep"):
                app_state["last_sentences"] = app_state["deep"]["df"]
            return csv, df, fig, interp

        r3_btn.click(fn=_run_deep, inputs=[t3, e3], outputs=[r3_file, r3_df, r3_plot, r3_interp])
        demo.load(fn=_run_deep, inputs=[t3, e3], outputs=[r3_file, r3_df, r3_plot, r3_interp])

    # Tab 4: Hybrid++ (Hierarchical + MTL + Ontology)
    with gr.Tab("4) Hybrid++ (Hierarchical + MTL + Ontology)"):
        t4 = gr.Textbox(lines=14, value=EXAMPLE_TEXT, label="Input Text")
        e4 = gr.Slider(minimum=1, maximum=50, value=3, label="Epochs")
        tw4 = gr.Slider(minimum=0.0, maximum=2.0, value=1.5, step=0.1, label="Tone weight")
        aw4 = gr.Slider(minimum=0.0, maximum=1.0, value=0.2, step=0.05, label="Alignment weight")
        r4_btn = gr.Button("Run Hybrid++")
        r4_file = gr.File(label="Download CSV")
        r4_df = gr.DataFrame(label="Predictions", interactive=False)
        r4_plot_t = gr.Plot(label="Tone × Sentiment")
        r4_plot_a = gr.Plot(label="Ontology Alignment (cosine)")
        r4_plot_s = gr.Plot(label="Tone Distribution by Section")
        r4_metrics = gr.DataFrame(label="Metrics", interactive=False)

        def _run_hybrid(text, epochs, tw, aw):
            csv, df, f1, f2, f3, metrics = run_hierarchical_hybrid(text, epochs, tone_weight=tw, align_weight=aw)
            if app_state.get("hybrid"):
                app_state["last_sentences"] = app_state["hybrid"]["df"]
            return csv, df, f1, f2, f3, metrics

        r4_btn.click(fn=_run_hybrid, inputs=[t4, e4, tw4, aw4], outputs=[r4_file, r4_df, r4_plot_t, r4_plot_a, r4_plot_s, r4_metrics])
        demo.load(fn=_run_hybrid, inputs=[t4, e4, tw4, aw4], outputs=[r4_file, r4_df, r4_plot_t, r4_plot_a, r4_plot_s, r4_metrics])

    # Tab 5: Explainability Dashboard
    with gr.Tab("5) 🧠 Explainability Dashboard"):
        gr.Markdown("Compare explanations across Rule-based, Classical ML, Deep, and Hybrid models.")
        # Input can be either a sentence typed directly or a dropdown from last run (we provide direct textbox)
        sent_input = gr.Textbox(label="Enter a sentence for cross-model explanation", lines=3, placeholder="Type or paste a sentence from your input...")
        compare_btn = gr.Button("Compare Explainability Across Models")
        summary_table = gr.DataFrame(label="Cross-model summary", interactive=False)
        deep_plot_out = gr.Plot(label="Deep: Token attention (Plotly)")
        cls_plot_out = gr.Plot(label="Classical: Top TF-IDF features")
        hybrid_plot_out = gr.Plot(label="Hybrid: Ontology embedding scatter")
        consistency_plot = gr.Plot(label="Model consistency summary")

        def _compare_sentence(sentence_text):
            if not sentence_text or str(sentence_text).strip() == "":
                return pd.DataFrame([["Error", "Please enter a sentence."]], columns=["Model", "Explanation"]), None, None, None, None
            summary_df, deep_fig, cls_fig, hy_fig = compare_explain_for_sentence(sentence_text)
            return summary_df, deep_fig, cls_fig, hy_fig, plot_consistency_summary_safe()

        # We use a wrapper to reuse logic from core.explainability but accept direct sentence text
        def compare_explain_for_sentence(sentence_text):
            # Build summary rows similar to previous standalone compare_explain function but for a single sentence
            records = []
            # Rule
            try:
                rule_expl = explain_rule_based_sentence(sentence_text)
                records.append(["Rule-based", ", ".join(rule_expl[:6])])
            except Exception as e:
                records.append(["Rule-based", f"Error: {e}"])
            # Classical
            try:
                cls_expl = explain_classical_sentence(sentence_text)
                if isinstance(cls_expl, dict) and "error" in cls_expl:
                    records.append(["Classical ML", cls_expl["error"]])
                    cls_fig = None
                else:
                    pred = cls_expl.get("prediction", "N/A")
                    local = cls_expl.get("local_features", [])
                    local_text = "; ".join([f"{f['feature']} ({f['contribution']:.3f})" for f in local]) if local else "No local features"
                    records.append(["Classical ML", f"Pred: {pred}; Local: {local_text}"])
                    # global plot if available
                    top = cls_expl.get("global_top", None)
                    if top is not None and isinstance(top, pd.DataFrame) and not top.empty:
                        import plotly.express as px
                        cls_fig = px.bar(top.nlargest(12, "Coefficient"), x="Feature", y="Coefficient", color="Direction", title="Classical: Top features (sentiment)")
                        cls_fig.update_layout(height=300, margin=dict(l=10, r=10, t=30, b=10))
                    else:
                        cls_fig = None
            except Exception as e:
                records.append(["Classical ML", f"Error: {e}"])
                cls_fig = None

            # Deep
            try:
                deep_expl = explain_deep_sentence(sentence_text)
                if isinstance(deep_expl, dict) and "error" in deep_expl:
                    records.append(["Deep (mBERT)", deep_expl["error"]])
                    deep_fig = None
                else:
                    toks = deep_expl.get("tokens", [])
                    w = deep_expl.get("weights", [])
                    pairs = []
                    for tok, wt in zip(toks, w):
                        if tok in ["[PAD]", "[CLS]", "[SEP]"]:
                            continue
                        pairs.append(f"{tok}:{wt:.3f}")
                    records.append(["Deep (mBERT)", ", ".join(pairs[:12]) or "No tokens"])
                    deep_fig = plot_attention_plotly(toks, w, title="mBERT: Token attention (first-layer avg)")
            except Exception as e:
                records.append(["Deep (mBERT)", f"Error: {e}"])
                deep_fig = None

            # Hybrid
            try:
                hy_expl = explain_hybrid_sentence(sentence_text)
                if isinstance(hy_expl, dict) and "error" in hy_expl:
                    records.append(["Hybrid++", hy_expl["error"]])
                    hy_fig = None
                else:
                    records.append(["Hybrid++", f"Ontology alignment: {hy_expl['ontology_alignment']:.3f}; Path: {hy_expl['ontology_path']}; Section: '{hy_expl.get('section_name', 'N/A')}' (influence: {hy_expl.get('section_influence', 0.0):.2f})"])
                    # build hybrid scatter if hybrid state available
                    hy_state = app_state.get("hybrid")
                    hy_fig = plot_ontology_scatter(hy_state) if hy_state else None
            except Exception as e:
                records.append(["Hybrid++", f"Error: {e}"])
                hy_fig = None

            summary_df = pd.DataFrame(records, columns=["Model", "Top Explanation"])
            return summary_df, deep_fig, cls_fig, hy_fig

        def plot_consistency_summary_safe():
            try:
                return plot_consistency_summary()
            except Exception:
                return None

        compare_btn.click(fn=_compare_sentence, inputs=[sent_input], outputs=[summary_table, deep_plot_out, cls_plot_out, hybrid_plot_out, consistency_plot])

    demo.launch()
```

## 📁 `core/app_state.py`

```python
class AppState(dict):
    """Global shared application state (for cross-model access)."""
    pass

# Singleton instance for all modules to import
app_state = AppState()
```

## 📁 `core/classical_ml.py`

```python
# -*- coding: utf-8 -*-
"""
core/classical_ml.py
Classical ML pipeline for ESG ABSA:
 - TF-IDF (word + char) featureizer
 - One-vs-Rest logistic regression for multi-label aspects
 - Logistic regression (or Dummy fallback) for sentiment & tone
 - Local (per-sentence) and global coefficient explanation helpers
"""

from typing import Tuple, List
import os
import tempfile

import numpy as np
import pandas as pd
from scipy.sparse import hstack, issparse

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier

from .utils import parse_document, safe_plot
from .lexicons import *
from .rule_based import polarity_basic, tone_basic
from .app_state import app_state


# -------------------------
# Featureizer
# -------------------------
class Featureizer:
    """
    Combined TF-IDF featureizer (word n-grams + char n-grams).
    Usage:
        f = Featureizer().fit(df_train)
        Xtr = f.transform(df_train)
        feat_names = f.feature_names()
    """
    def __init__(self, max_word=3000, max_char=2000):
        self.word_vec = TfidfVectorizer(ngram_range=(1, 2), max_features=max_word, sublinear_tf=True)
        self.char_vec = TfidfVectorizer(analyzer="char", ngram_range=(3, 5), max_features=max_char, sublinear_tf=True)
        self._fitted = False

    def fit(self, df: pd.DataFrame):
        texts = df["Sentence_Text"].astype(str).tolist()
        self.word_vec.fit(texts)
        self.char_vec.fit(texts)
        self._fitted = True
        return self

    def transform(self, df: pd.DataFrame):
        if not self._fitted:
            raise RuntimeError("Featureizer must be fitted before transform()")
        texts = df["Sentence_Text"].astype(str).tolist()
        W = self.word_vec.transform(texts)
        C = self.char_vec.transform(texts)
        return hstack([W, C], format="csr")

    def feature_names(self) -> np.ndarray:
        """Return numpy array of combined feature names (word + prefixed char)."""
        if not self._fitted:
            raise RuntimeError("Featureizer must be fitted before calling feature_names()")
        w = list(self.word_vec.get_feature_names_out())
        c = ["<char>_" + x for x in self.char_vec.get_feature_names_out()]
        return np.array(w + c)


# -------------------------
# Small helpers
# -------------------------
def _safe_fit_classifier(clf, X, y):
    """
    Fit classifier with fallback when y has a single unique value.
    Returns fitted classifier.
    """
    if len(np.unique(y)) < 2:
        # fallback to dummy classifier that always predicts the majority
        dummy = DummyClassifier(strategy="most_frequent")
        dummy.fit(X, y)
        return dummy
    else:
        clf.fit(X, y)
        return clf


def coef_table_binary_safe(clf, feat_names, label_type="Sentiment", topk=8) -> pd.DataFrame:
    """
    Build a DataFrame of top positive/negative coefficients for a binary/multiclass linear classifier.
    Compatible with DummyClassifier (which does not have coef_).
    """
    if hasattr(clf, "coef_"):
        coefs = clf.coef_
        classes = list(clf.classes_)
        # for binary with sklearn returning shape (n_classes,) sometimes handled
        if coefs.ndim == 1:
            coefs = np.vstack([-coefs, coefs])
            classes = [f"Not-{classes[0]}", classes[0]]
    else:
        # DummyClassifier or other without coef_ -> produce empty table
        return pd.DataFrame([], columns=["Task","Class","Direction","Rank","Feature","Coefficient"])

    rows = []
    for ci, cname in enumerate(classes):
        coef = coefs[ci]
        pos_idx = np.argsort(coef)[-topk:][::-1]
        neg_idx = np.argsort(coef)[:topk]
        for rank, fi in enumerate(pos_idx, 1):
            rows.append([label_type, cname, "Positive", rank, feat_names[fi], float(coef[fi])])
        for rank, fi in enumerate(neg_idx, 1):
            rows.append([label_type, cname, "Negative", rank, feat_names[fi], float(coef[fi])])
    return pd.DataFrame(rows, columns=["Task","Class","Direction","Rank","Feature","Coefficient"])


def coef_table_aspect(clf_ovr, feat_names, topk=6) -> pd.DataFrame:
    """
    For OneVsRestClassifier of aspects: iterate over estimators and extract top features.
    If estimator missing coef_ (e.g., Dummy), skip gracefully.
    """
    rows = []
    classes = list(clf_ovr.classes_) if hasattr(clf_ovr, "classes_") else []
    estimators = getattr(clf_ovr, "estimators_", [])
    for cname, est in zip(classes, estimators):
        if not hasattr(est, "coef_"):
            continue
        coef = est.coef_.ravel()
        pos_idx = np.argsort(coef)[-topk:][::-1]
        neg_idx = np.argsort(coef)[:topk]
        for rank, fi in enumerate(pos_idx, 1):
            rows.append(["Aspect", cname, "Positive", rank, feat_names[fi], float(coef[fi])])
        for rank, fi in enumerate(neg_idx, 1):
            rows.append(["Aspect", cname, "Negative", rank, feat_names[fi], float(coef[fi])])
    return pd.DataFrame(rows, columns=["Task","Class","Direction","Rank","Feature","Coefficient"])


def local_explain(x_row, feat_names, clf, pred_label=None, topk=5):
    """
    Local (per-sample) explanation by multiplying feature values by linear coefficients.
    x_row must be a 1xN sparse matrix (csr) from Featureizer.transform.
    """
    # Ensure x_row is 1xN sparse matrix
    if not hasattr(x_row, "toarray") and not issparse(x_row):
        # try converting list -> array
        x_arr = np.asarray(x_row).ravel()
    else:
        x_arr = x_row.toarray().ravel()

    if hasattr(clf, "coef_"):
        coefs = clf.coef_
        classes = list(getattr(clf, "classes_", []))
        if coefs.ndim == 1:
            coef = coefs
        else:
            if pred_label is not None and pred_label in classes:
                coef = coefs[classes.index(pred_label)]
            else:
                coef = np.mean(coefs, axis=0)
    else:
        # Dummy fallback -> no informative coefficients
        return []

    contrib = x_arr * coef
    nz = np.where(x_arr != 0)[0]
    if nz.size == 0:
        return []
    idx_sorted = nz[np.argsort(np.abs(contrib[nz]))[::-1][:topk]]
    return [{"feature": feat_names[i], "contribution": float(contrib[i])} for i in idx_sorted]


# -------------------------
# Main runner
# -------------------------
def build_ml_df(raw: str) -> pd.DataFrame:
    """Create a dataframe with weak labels from parsed sentences."""
    sents = parse_document(raw)
    rows = []
    for s in sents:
        asp = [a for a in ASPECT_LEX.keys() if any_match(ASPECT_LEX[a], s.text)]
        rows.append({
            "Sentence_ID": s.idx,
            "Sentence_Text": s.text,
            "Section": s.section,
            "Section_Type": s.section_type,
            "Language": s.lang,
            "Aspect_Weak": ", ".join(asp) if asp else "General",
            "Sentiment_Weak": polarity_basic(s.text),
            "Tone_Weak": tone_basic(s.text)
        })
    return pd.DataFrame(rows)


def run_classical_ml(raw_text: str) -> Tuple[str, pd.DataFrame, object, pd.DataFrame, pd.DataFrame]:
    """
    Run classical ML pipeline:
     - Build dataset
     - Fit TF-IDF Featureizer
     - Train OneVsRestClassifier (LogReg) for aspects
     - Train LogisticRegression for sentiment and tone (or Dummy fallback)
     - Return CSV path, validation dataframe, matplotlib figure, coef_sent, coef_aspect
    """
    df = build_ml_df(raw_text)
    if len(df) < 2:
        empty = pd.DataFrame()
        fig = safe_plot(lambda ax: (ax.text(0.5, 0.5, "Not enough data", ha="center"), ax.axis("off")), "Classical ML")
        app_state["classical"] = None
        return None, empty, fig, empty, empty

    # Train / validation split
    tr, va = train_test_split(df, test_size=0.4, random_state=42)
    feat = Featureizer().fit(tr)
    Xtr = feat.transform(tr)
    Xva = feat.transform(va)
    feat_names = feat.feature_names()

    # Multi-label aspects
    y_aspect = [a.split(", ") if isinstance(a, str) and a else ["General"] for a in tr["Aspect_Weak"]]
    mlb = MultiLabelBinarizer().fit(y_aspect)
    Ytr = mlb.transform(y_aspect)

    # Fit classifiers with safe fallback
    clfA = OneVsRestClassifier(LogisticRegression(max_iter=500, solver="liblinear"))
    try:
        clfA.fit(Xtr, Ytr)
    except Exception:
        # If something fails, fit dummy per-class classifier via OneVsRest with DummyClassifier
        estimators = [DummyClassifier(strategy="most_frequent").fit(Xtr, Ytr[:, i]) for i in range(Ytr.shape[1])]
        # Create a simple object to mimic estimators_ and classes_
        class SimpleOVR:
            pass
        clfA = SimpleOVR()
        clfA.classes_ = mlb.classes_
        clfA.estimators_ = estimators

    # Sentiment & Tone (single-label)
    y_sent = tr["Sentiment_Weak"].values
    y_tone = tr["Tone_Weak"].values
    clfS = _safe_fit_classifier(LogisticRegression(max_iter=500, solver="liblinear"), Xtr, y_sent)
    clfT = _safe_fit_classifier(LogisticRegression(max_iter=500, solver="liblinear"), Xtr, y_tone)

    # Predictions on validation
    # Aspects (OneVsRest or fallback)
    try:
        Pa = clfA.predict(Xva)
        predsA = mlb.inverse_transform(Pa)
    except Exception:
        # fallback: predict empty aspect list
        predsA = [("General",) for _ in range(Xva.shape[0])]

    sentP = clfS.predict(Xva)
    toneP = clfT.predict(Xva)

    out = va.copy().reset_index(drop=True)
    out["Aspect_Pred"] = [", ".join(list(a)) for a in predsA]
    out["Sentiment_Pred"] = sentP
    out["Tone_Pred"] = toneP
    out["Ontology_Path"] = [
        "; ".join([CANON_PATHS.get(a, "General → Misc") for a in (a_list if isinstance(a_list, (list, tuple)) else [a_list])])
        for a_list in predsA
    ]

    # Coefficient tables
    coef_sent = coef_table_binary_safe(clfS, feat_names, "Sentiment")
    coef_aspect = coef_table_aspect(clfA, feat_names)

    def _plot(ax):
        if out.empty:
            ax.text(0.5, 0.5, "No data", ha="center")
            ax.axis("off")
            return
        out["Sentiment_Pred"].value_counts().plot(kind="bar", ax=ax)
        ax.set_ylabel("Count")

    fig = safe_plot(_plot, "Classical ML: Sentiment Predictions (val)")

    out_csv = os.path.join(tempfile.gettempdir(), "esg_classical_ml_outputs.csv")
    out.to_csv(out_csv, index=False, encoding="utf-8-sig")

    # persist artifacts
    app_state["classical"] = {
        "df_train": tr.reset_index(drop=True),
        "df_val": out,
        "feat": feat,
        "feat_names": feat_names,
        "clfS": clfS,
        "clfA": clfA,
        "clfT": clfT,
        "coef_sent": coef_sent,
        "coef_aspect": coef_aspect,
        "mlb": mlb,
        "csv": out_csv
    }

    return out_csv, out, fig, coef_sent, coef_aspect


# -------------------------
# Explain helper
# -------------------------
def explain_classical_sentence(sentence_text: str):
    """
    Provide prediction + local + global explanations for a single sentence.
    Requires that run_classical_ml has been executed at least once (app_state['classical'] set).
    """
    state = app_state.get("classical")
    if not state:
        return {"error": "Classical model not run yet."}

    feat = state["feat"]
    clfS = state["clfS"]
    feat_names = state["feat_names"]

    X = feat.transform(pd.DataFrame([{"Sentence_Text": sentence_text}]))
    try:
        pred = clfS.predict(X)[0]
    except Exception as e:
        pred = None

    local = local_explain(X, feat_names, clfS, pred_label=pred, topk=6)
    # Global top features for sentiment (state['coef_sent'] is a DataFrame)
    top_glob = state.get("coef_sent", pd.DataFrame()).nlargest(8, "Coefficient") if isinstance(state.get("coef_sent"), pd.DataFrame) and not state.get("coef_sent").empty else pd.DataFrame()

    return {"prediction": pred, "local_features": local, "global_top": top_glob}
```

## 📁 `core/deep_model.py`

```python
# -*- coding: utf-8 -*-
"""
core/deep_model.py
Deep learning module (mBERT) for ESG ABSA:
 - Light-weight training loop for demo / explainability
 - Extracts attention-based token importances (simple first-layer/head averaging)
 - Returns CSV, DataFrame, matplotlib figure and an interpretability head table
 - Safe fallbacks if Transformers models cannot be loaded (e.g., offline or CPU-only)
"""

import os
import tempfile
from typing import Optional, Tuple, Dict, Any, List
import re
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader

from .utils import parse_document, safe_plot
from .app_state import app_state

# Use transformers if available; otherwise provide graceful fallback
try:
    from transformers import BertTokenizer, BertModel
    _TRANSFORMERS_AVAILABLE = True
except Exception:
    _TRANSFORMERS_AVAILABLE = False

# Default model names
BERT_BASE = "bert-base-multilingual-cased"

DEVICE = torch.device("cpu")


# -------------------------
# Lightweight mBERT wrapper
# -------------------------
class SimpleDLModel(nn.Module):
    """
    Minimal mBERT-based model:
      - pooled BERT representation -> dropout -> two heads (sentiment, tone)
      - returns attentions if underlying model provides them
    """
    def __init__(self, base_model_name: str = BERT_BASE, hidden_dim: int = 768, tone_n: int = 4, sent_n: int = 3):
        super().__init__()
        self.base_model_name = base_model_name
        self.bert = None
        self.hidden_dim = hidden_dim
        # We'll load BertModel lazily (inside `init_base`), to allow graceful fallback
        if _TRANSFORMERS_AVAILABLE:
            try:
                self.bert = BertModel.from_pretrained(base_model_name, output_attentions=True)
                # if model has different hidden size, update hidden_dim accordingly
                self.hidden_dim = getattr(self.bert.config, "hidden_size", self.hidden_dim)
            except Exception as e:
                # fallback to None; we will use random embeddings if Bert unavailable
                self.bert = None

        # heads
        self.drop = nn.Dropout(0.2)
        self.sent_head = nn.Linear(self.hidden_dim, sent_n)
        self.tone_head = nn.Linear(self.hidden_dim, tone_n)

    def forward(self, ids: Optional[torch.Tensor], mask: Optional[torch.Tensor]):
        """
        If self.bert is available, run it and return (sent_logits, tone_logits, attentions).
        Otherwise, generate random embeddings for demo mode.
        """
        if self.bert is not None and ids is not None and mask is not None:
            out = self.bert(ids, attention_mask=mask, output_attentions=True, return_dict=True)
            pooled = out.pooler_output  # (B, hidden)
            pooled = self.drop(pooled)
            s = self.sent_head(pooled)
            t = self.tone_head(pooled)
            atts = out.attentions if hasattr(out, "attentions") else None
            return s, t, atts
        else:
            # demo / fallback: create deterministic "embeddings" from ids sum if possible
            if ids is None:
                # produce zeros
                B = 1
                pooled = torch.zeros(B, self.hidden_dim)
            else:
                B = ids.size(0)
                # simple embedding: sum of ids -> expand to hidden_dim with sin transform
                sums = ids.to(torch.float32).sum(dim=1).unsqueeze(1)  # (B,1)
                pooled = torch.sin(sums * (torch.arange(1, self.hidden_dim + 1, dtype=torch.float32).unsqueeze(0) * 0.01))
            pooled = self.drop(pooled)
            s = self.sent_head(pooled)
            t = self.tone_head(pooled)
            return s, t, None


# -------------------------
# Dataset helper
# -------------------------
class DLDataset(Dataset):
    def __init__(self, texts: List[str], sent_labels: List[int], tone_labels: List[int], tokenizer=None, max_len=64):
        self.texts = texts
        self.sent = sent_labels
        self.tone = tone_labels
        self.tok = tokenizer
        self.max_len = max_len

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        t = self.texts[idx]
        if self.tok is not None:
            enc = self.tok(t, truncation=True, padding="max_length", max_length=self.max_len, return_tensors="pt")
            input_ids = enc["input_ids"].squeeze(0)
            att_mask = enc["attention_mask"].squeeze(0)
        else:
            # fallback: create numeric tokens from character ordinals
            toks = [ord(c) % 30522 for c in t[:self.max_len]]
            padding = [0] * (self.max_len - len(toks))
            input_ids = torch.tensor(toks + padding, dtype=torch.long)
            att_mask = torch.tensor([1] * len(toks) + [0] * len(padding), dtype=torch.long)
        return {
            "ids": input_ids,
            "mask": att_mask,
            "y_sent": torch.tensor(self.sent[idx], dtype=torch.long),
            "y_tone": torch.tensor(self.tone[idx], dtype=torch.long),
            "text": t
        }


# -------------------------
# Labels mapping
# -------------------------
def labels_for_dl(texts: List[str]):
    sent_map = {"Negative": 0, "Neutral": 1, "Positive": 2}
    tone_map = {"Commitment": 0, "Action": 1, "Outcome": 2, "Unknown": 3}
    # The above is intentionally compact but may be hard to read; simpler mapping below:
    sLabs = []
    tLabs = []
    for t in texts:
        # sentiment
        if __import__("re").search(r"(meningkat|improv|achiev|berhasil|improve|enhanc|strengthen|boost)", t, re.I):
            sLabs.append(2)
        elif __import__("re").search(r"(tantangan|krisis|risiko|turun|penurunan|decline|problem|shortage)", t, re.I):
            sLabs.append(0)
        else:
            sLabs.append(1)
        # tone
        if __import__("re").search(r"(telah|achieved|resulted|delivered|successfully|tercapai|mencapai)", t, re.I):
            tLabs.append(2)
        elif __import__("re").search(r"(melakukan|implement|adopt|launch|initiated|mengadopsi|menerapkan)", t, re.I):
            tLabs.append(1)
        elif __import__("re").search(r"(berkomitmen|commitment|we are committed|menargetkan|target|aim to)", t, re.I):
            tLabs.append(0)
        else:
            tLabs.append(3)
    return sLabs, tLabs


# -------------------------
# Main runner
# -------------------------
def run_deep_learning(raw_text: str, epochs: int = 1) -> Tuple[Optional[str], pd.DataFrame, object, pd.DataFrame]:
    """
    Run a light-weight deep learning demo:
      - parse text
      - prepare labels (weak labels)
      - build small DataLoader
      - train for `epochs` (default=1) on CPU
      - collect attention weights (if available)
      - return csv path, dataframe, matplotlib figure, and an interpretability dataframe

    Safe even when Transformers isn't available.
    """
    sents = parse_document(raw_text)
    if not sents:
        empty = pd.DataFrame()
        fig = safe_plot(lambda ax: (ax.text(0.5, 0.5, "No data", ha="center"), ax.axis("off")), "Deep Learning")
        app_state["deep"] = None
        return None, empty, fig, empty

    texts = [s.text for s in sents]
    sLabs, tLabs = labels_for_dl(texts)

    # Load tokenizer if available
    tokenizer = None
    if _TRANSFORMERS_AVAILABLE:
        try:
            tokenizer = BertTokenizer.from_pretrained(BERT_BASE)
        except Exception:
            tokenizer = None

    ds = DLDataset(texts, sLabs, tLabs, tokenizer=tokenizer, max_len=64)
    dl = DataLoader(ds, batch_size=4, shuffle=True)

    # build model
    model = SimpleDLModel(base_model_name=BERT_BASE)
    model = model.to(DEVICE)
    opt = torch.optim.AdamW(model.parameters(), lr=2e-5)
    ce = nn.CrossEntropyLoss()

    # train loop (very light)
    model.train()
    for epoch in range(max(1, int(epochs))):
        for batch in dl:
            ids = batch["ids"].to(DEVICE)
            mask = batch["mask"].to(DEVICE)
            ys = batch["y_sent"].to(DEVICE)
            yt = batch["y_tone"].to(DEVICE)
            opt.zero_grad()
            ls, lt, _ = model(ids, mask)
            loss = ce(ls, ys) + 0.5 * ce(lt, yt)
            loss.backward()
            opt.step()

    # inference & attention extraction
    model.eval()
    preds_sent = []
    preds_tone = []
    token_attentions: Dict[int, Dict[str, Any]] = {}
    sample_idx = 0
    with torch.no_grad():
        for batch in DataLoader(ds, batch_size=4, shuffle=False):
            ids = batch["ids"].to(DEVICE)
            mask = batch["mask"].to(DEVICE)
            texts_b = batch["text"]
            ls, lt, atts = model(ids, mask)
            ps = torch.argmax(ls, dim=1).cpu().numpy()
            pt = torch.argmax(lt, dim=1).cpu().numpy()
            preds_sent.extend(ps.tolist())
            preds_tone.extend(pt.tolist())

            # attentions: if provided, average heads & average query positions to get per-token weight
            if atts is not None and len(atts) > 0:
                # atts is tuple(list) of layers: each tensor (B, heads, seq, seq)
                try:
                    layer0 = atts[0].cpu().numpy()  # shape (B, heads, seq, seq)
                    head_avg = layer0.mean(axis=1).mean(axis=1)  # (B, seq)
                except Exception:
                    head_avg = None
            else:
                head_avg = None

            for bi in range(len(texts_b)):
                toks = None
                weights = None
                if tokenizer is not None:
                    # convert ids to tokens
                    raw_ids = ids[bi].cpu().tolist()
                    toks = tokenizer.convert_ids_to_tokens(raw_ids)
                else:
                    # simple char-based tokens
                    toks = list(texts_b[bi])[:64]
                if head_avg is not None:
                    w = head_avg[bi]
                    # mask pads if mask present
                    att_mask = batch["mask"][bi].cpu().numpy()
                    w = w * att_mask
                    if w.sum() > 0:
                        w = w / w.sum()
                    weights = w.tolist()
                else:
                    # fallback: uniform weights on non-pad tokens
                    att_mask = batch["mask"][bi].cpu().numpy()
                    nonzero = att_mask.sum()
                    if nonzero > 0:
                        weights = (att_mask / nonzero).tolist()
                    else:
                        weights = [1.0 / max(1, len(toks))] * len(toks)

                token_attentions[sample_idx] = {"tokens": toks, "weights": weights, "text": texts_b[bi]}
                sample_idx += 1

    # map preds to labels
    sent_map = {0: "Negative", 1: "Neutral", 2: "Positive"}
    tone_map = {0: "Commitment", 1: "Action", 2: "Outcome", 3: "Unknown"}

    sent_labels = [sent_map.get(int(i), "Neutral") for i in preds_sent]
    tone_labels = [tone_map.get(int(i), "Unknown") for i in preds_tone]

    # build result df + CSV
    rows = []
    for i, s in enumerate(sents):
        toks_entry = token_attentions.get(i, {"tokens": [], "weights": []})
        top_tokens = ", ".join([t for t in toks_entry.get("tokens", []) if t not in ["[PAD]", "[CLS]", "[SEP]"]][:8])
        rows.append({
            "Sentence_ID": s.idx,
            "Sentence_Text": s.text,
            "Predicted_Sentiment": sent_labels[i] if i < len(sent_labels) else "Neutral",
            "Predicted_Tone": tone_labels[i] if i < len(tone_labels) else "Unknown",
            "TopTokens_Attention": top_tokens
        })

    df = pd.DataFrame(rows)
    out_csv = os.path.join(tempfile.gettempdir(), "esg_deeplearning_outputs.csv")
    df.to_csv(out_csv, index=False, encoding="utf-8-sig")

    # Persist deep artifacts to shared state
    app_state["deep"] = {"df": df, "token_att": token_attentions, "csv": out_csv, "tokenizer": (tokenizer if tokenizer is not None else None), "model": model}

    # quick plot: distribution of predicted sentiments (matplotlib)
    def _plot(ax):
        if df.empty:
            ax.text(0.5, 0.5, "No data", ha="center")
            ax.axis("off")
            return
        df["Predicted_Sentiment"].value_counts().plot(kind="bar", ax=ax)
        ax.set_ylabel("Count")

    fig = safe_plot(_plot, "Deep Learning: Sentiment Predictions")
    interp_df = df[["Sentence_Text", "TopTokens_Attention"]].head(8)

    return out_csv, df, fig, interp_df


# -------------------------
# Explain helper
# -------------------------
def explain_deep_sentence(sentence_text: str, sentence_idx: Optional[int] = None):
    """
    Find the matching sentence in app_state['deep'] token_att (by text or index) and return tokens + weights.
    """
    state = app_state.get("deep")
    if not state:
        return {"error": "Deep model not run yet."}
    token_att = state.get("token_att", {})
    # match by provided index
    if sentence_idx is not None and sentence_idx in token_att:
        return {"tokens": token_att[sentence_idx]["tokens"], "weights": token_att[sentence_idx]["weights"]}

    # match by text
    for k, v in token_att.items():
        if v.get("text") and v["text"].strip() == sentence_text.strip():
            return {"tokens": v["tokens"], "weights": v["weights"]}

    # fallback to first
    if not token_att:
        return {"error": "No token attention available."}
    first_k = next(iter(token_att))
    return {"tokens": token_att[first_k]["tokens"], "weights": token_att[first_k]["weights"]}


# -------------------------
# Plotly helper
# -------------------------
def plot_attention_plotly(tokens: List[str], weights: List[float], title: str = "Attention"):
    """
    Build a small Plotly heatmap-like visual where x = tokens and z = weights.
    Returns a plotly.graph_objects.Figure.
    """
    try:
        import plotly.graph_objects as go
        toks = [t for t in tokens if t not in ["[PAD]"]]
        w = weights[:len(toks)]
        fig = go.Figure(data=go.Heatmap(z=[w], x=toks, y=["attention"], colorscale="Viridis"))
        fig.update_layout(title=title, height=260, margin=dict(l=10, r=10, t=30, b=10))
        return fig
    except Exception as e:
        # if Plotly not available, return None
        return None
```

## 📁 `core/explainability.py`

```python
# -*- coding: utf-8 -*-
"""
core/explainability.py
Cross-model explainability and visualization layer for ESG ABSA.
Integrates outputs from rule-based, classical, deep, and hybrid models
to produce comparative dashboards and interpretable summaries.
"""

import numpy as np
import pandas as pd

from .app_state import app_state
from .utils import safe_plot
from .deep_model import plot_attention_plotly
from .hybrid_model import plot_ontology_scatter


# -------------------------
# Helper: safe retrieve
# -------------------------
def _get_df_safe(key: str) -> pd.DataFrame:
    state = app_state.get(key)
    if not state:
        return pd.DataFrame()
    if isinstance(state, dict):
        return state.get("df", pd.DataFrame())
    return pd.DataFrame()


# -------------------------
# Model comparison summary
# -------------------------
def compare_explain():
    """
    Combine predictions from rule-based, classical, deep, and hybrid models
    to highlight overlaps and divergences across sentiment/tone/aspect levels.
    Returns: comparison DataFrame, matplotlib fig, and optional plotly scatter.
    """
    df_rule = _get_df_safe("rule")
    df_class = _get_df_safe("classical")
    df_deep = _get_df_safe("deep")
    df_hyb = _get_df_safe("hybrid")

    # unify columns
    if df_rule.empty and df_class.empty and df_deep.empty and df_hyb.empty:
        fig = safe_plot(lambda ax: (ax.text(0.5, 0.5, "No data yet", ha="center"), ax.axis("off")), "Explainability")
        return pd.DataFrame(), fig, None

    dfs = []
    for name, df in [("Rule-based", df_rule), ("Classical", df_class),
                     ("Deep", df_deep), ("Hybrid", df_hyb)]:
        if df is None or df.empty:
            continue
        # unify into columns: Sentence_Text, Sentiment, Tone
        if "Sentiment_Pred" in df.columns:
            sent_col = "Sentiment_Pred"
        elif "RQ2_Sentiment" in df.columns:
            sent_col = "RQ2_Sentiment"
        elif "RQ1_Baseline_Sentiment" in df.columns:
            sent_col = "RQ1_Baseline_Sentiment"
        else:
            sent_col = None
        if "Tone_Pred" in df.columns:
            tone_col = "Tone_Pred"
        elif "RQ2_Tone" in df.columns:
            tone_col = "RQ2_Tone"
        else:
            tone_col = None
        base = pd.DataFrame({
            "Sentence_Text": df["Sentence_Text"] if "Sentence_Text" in df.columns else df.iloc[:, 0],
            "Sentiment": df[sent_col] if sent_col else "Neutral",
            "Tone": df[tone_col] if tone_col else "Unknown",
        })
        base["Model"] = name
        dfs.append(base)

    merged = pd.concat(dfs, ignore_index=True)

    # Compute disagreement count (sentence level)
    grp = merged.groupby("Sentence_Text")["Sentiment"].nunique().reset_index(name="Sentiment_Disagreement")
    avg_disagreement = grp["Sentiment_Disagreement"].mean() if not grp.empty else 0.0

    # Visualization
    def plot_disagreement(ax):
        if merged.empty:
            ax.text(0.5, 0.5, "No models to compare", ha="center")
            ax.axis("off")
            return
        (merged.groupby(["Model", "Sentiment"]).size()
               .unstack(fill_value=0)
               .plot(kind="bar", stacked=True, ax=ax))
        ax.set_ylabel("Sentence Count")
        ax.set_title(f"Cross-model Sentiment Comparison (Disagreement: {avg_disagreement:.2f})")

    fig = safe_plot(plot_disagreement, "Model Sentiment Comparison")

    # optional hybrid scatter
    hybrid_state = app_state.get("hybrid")
    plotly_scatter = None
    if hybrid_state:
        try:
            plotly_scatter = plot_ontology_scatter(hybrid_state)
        except Exception:
            plotly_scatter = None

    return merged, fig, plotly_scatter


# -------------------------
# Explainability fusion
# -------------------------
def explain_sentence_across_models(sentence_text: str):
    """
    Compare the same sentence across all available models and produce a consolidated explanation dict.
    Returns: dict with keys: 'sentence', 'rule', 'classical', 'deep', 'hybrid'
    """
    explanations = {"sentence": sentence_text}

    # Rule-based
    try:
        from .rule_based import explain_rule_based_sentence
        explanations["rule"] = explain_rule_based_sentence(sentence_text)
    except Exception:
        explanations["rule"] = ["(unavailable)"]

    # Classical ML
    try:
        from .classical_ml import explain_classical_sentence
        explanations["classical"] = explain_classical_sentence(sentence_text)
    except Exception:
        explanations["classical"] = {"error": "unavailable"}

    # Deep
    try:
        from .deep_model import explain_deep_sentence
        deep_expl = explain_deep_sentence(sentence_text)
        if isinstance(deep_expl, dict) and "tokens" in deep_expl:
            fig = plot_attention_plotly(deep_expl["tokens"], deep_expl["weights"], title="Deep Attention")
            explanations["deep"] = {"tokens": deep_expl["tokens"], "weights": deep_expl["weights"], "plot": fig}
        else:
            explanations["deep"] = deep_expl
    except Exception as e:
        explanations["deep"] = {"error": str(e)}

    # Hybrid
    try:
        from .hybrid_model import explain_hybrid_sentence
        explanations["hybrid"] = explain_hybrid_sentence(sentence_text)
    except Exception:
        explanations["hybrid"] = {"error": "unavailable"}

    return explanations


# -------------------------
# Visualization of consistency
# -------------------------
def plot_consistency_summary():
    """
    Build a simple consistency heatmap across model pairs.
    """
    dfs = {
        "Rule-based": _get_df_safe("rule"),
        "Classical": _get_df_safe("classical"),
        "Deep": _get_df_safe("deep"),
        "Hybrid": _get_df_safe("hybrid")
    }
    # extract sentiment vectors
    sentiment_matrix = {}
    for k, df in dfs.items():
        if df.empty:
            continue
        sent_col = next((c for c in df.columns if "Sentiment" in c), None)
        if sent_col:
            sentiment_matrix[k] = df[sent_col].reset_index(drop=True)
    if not sentiment_matrix:
        fig = safe_plot(lambda ax: (ax.text(0.5, 0.5, "No data", ha="center"), ax.axis("off")), "Consistency")
        return fig

    # compute pairwise agreements
    models = list(sentiment_matrix.keys())
    n = len(models)
    mat = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i == j:
                mat[i, j] = 1.0
            else:
                si = sentiment_matrix[models[i]]
                sj = sentiment_matrix[models[j]]
                m = min(len(si), len(sj))
                if m == 0:
                    mat[i, j] = 0.0
                else:
                    mat[i, j] = (si[:m] == sj[:m]).mean()

    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(4, 4))
    im = ax.imshow(mat, cmap="Blues")
    ax.set_xticks(range(n))
    ax.set_xticklabels(models, rotation=45, ha="right")
    ax.set_yticks(range(n))
    ax.set_yticklabels(models)
    for i in range(n):
        for j in range(n):
            ax.text(j, i, f"{mat[i,j]:.2f}", ha="center", va="center", color="black", fontsize=8)
    plt.title("Sentiment Consistency Matrix")
    plt.tight_layout()
    return fig
```

## 📁 `core/hybrid_model.py`

```python
# -*- coding: utf-8 -*-
"""
core/hybrid_model.py
Hierarchical encoder + MTL Hybrid model (Hybrid++) for ESG ABSA.

This module is CPU-friendly and robust:
 - Uses a small transformer (DistilBERT) when available for sentence encoding.
 - Falls back to deterministic embeddings when transformers are not available.
 - Provides HierarchicalEncoder, MTLHybrid, and a run_hierarchical_hybrid() function
   which returns CSV, dataframe, matplotlib figures, and metrics.
 - Persists artifacts into core.app_state.app_state["hybrid"] for explainability.
"""

import os
import tempfile
from collections import defaultdict
from typing import List, Tuple, Optional
import re
import numpy as np
import pandas as pd
import torch
import torch.nn as nn

from .utils import parse_document, safe_plot
from .lexicons import ASPECT_LEX, CANON_PATHS, any_match
from .app_state import app_state
from .rule_based import polarity_basic, tone_basic

# Try to import transformers (distilbert) if available
try:
    from transformers import AutoTokenizer, AutoModel
    _TRANSFORMERS_AVAILABLE = True
except Exception:
    _TRANSFORMERS_AVAILABLE = False

# default small encoder
HF_SMALL = "distilbert-base-multilingual-cased"
DEVICE = torch.device("cpu")


# -------------------------
# Encoder util (small)
# -------------------------
_tokenizer_small = None
_model_small = None
_hidden_size = 768

if _TRANSFORMERS_AVAILABLE:
    try:
        _tokenizer_small = AutoTokenizer.from_pretrained(HF_SMALL)
        _model_small = AutoModel.from_pretrained(HF_SMALL)
        _model_small.to(DEVICE)
        _model_small.eval()
        _hidden_size = getattr(_model_small.config, "hidden_size", _hidden_size)
        # freeze weights by default for fast training
        for p in _model_small.parameters():
            p.requires_grad = False
    except Exception:
        _tokenizer_small = None
        _model_small = None
        _hidden_size = 768


def encode_texts_small(texts: List[str], max_len: int = 96, batch: int = 8) -> torch.Tensor:
    """
    Encode a list of sentences to sentence vectors (N x hidden).
    Uses _model_small if available (DistilBERT); otherwise fallback deterministic vectors.
    """
    if _model_small is not None and _tokenizer_small is not None:
        embs = []
        with torch.no_grad():
            for i in range(0, len(texts), batch):
                chunk = texts[i:i + batch]
                enc = _tokenizer_small(chunk, truncation=True, padding=True, max_length=max_len, return_tensors="pt")
                enc = {k: v.to(DEVICE) for k, v in enc.items()}
                out = _model_small(**enc)
                # use mean pooling of last_hidden_state w.r.t attention mask
                last = out.last_hidden_state  # (B, seq, hidden)
                mask = enc["attention_mask"].unsqueeze(-1)  # (B, seq, 1)
                pooled = (last * mask).sum(1) / mask.sum(1).clamp(min=1)
                embs.append(pooled.cpu())
        if embs:
            return torch.cat(embs, dim=0)
        else:
            return torch.zeros(0, _hidden_size)
    else:
        # deterministic fallback: use simple char-based embedding
        embs = []
        for t in texts:
            arr = np.frombuffer(t.encode("utf-8", errors="ignore")[:max_len].ljust(max_len, b"\0"), dtype=np.uint8).astype(np.float32)
            # project to hidden size (repeat/truncate)
            if arr.size < _hidden_size:
                rep = np.pad(arr, (0, _hidden_size - arr.size))
            else:
                rep = arr[:_hidden_size]
            # simple scaling
            rep = (rep - rep.mean()) / (rep.std() + 1e-6)
            embs.append(rep)
        if embs:
            return torch.tensor(np.vstack(embs), dtype=torch.float32)
        else:
            return torch.zeros(0, _hidden_size)


# -------------------------
# Ontology nodes
# -------------------------
ONTO_NODES_FULL = sorted(set(ASPECT_LEX.keys()))


# -------------------------
# Hierarchical Encoder (light)
# -------------------------
class HierarchicalEncoder(nn.Module):
    """
    Simple hierarchical encoder:
      - section-type embeddings
      - for each section compute a pooled representation
      - produce per-sentence contextualized vector and document vector
    """
    def __init__(self, hidden: int = None, sec_types: Optional[List[str]] = None):
        super().__init__()
        h = hidden or _hidden_size
        self.hidden = h
        self.sec_types = sorted(set(sec_types or ["General"]))
        self.sec_type2id = {t: i for i, t in enumerate(self.sec_types)}
        self.sec_type_emb = nn.Embedding(len(self.sec_type2id), h)
        self.proj = nn.Linear(h, h)
        # Use a lightweight MultiheadAttention for section cross-talk
        self.cross = nn.MultiheadAttention(embed_dim=h, num_heads=4, batch_first=True)

    def forward(self, sent_vecs: torch.Tensor, sections: List[str], sec_types: List[str]) -> Tuple[torch.Tensor, torch.Tensor]:
        """
        Args:
            sent_vecs: (N, hidden)
            sections: list of N section names (strings)
            sec_types: list of N section type names (strings)
        Returns:
            per_sentence_vectors: (N, hidden)
            doc_vector: (hidden,)
        """
        if sent_vecs.numel() == 0:
            return torch.zeros(0, self.hidden), torch.zeros(self.hidden)

        by_sec = defaultdict(list)
        for i, sec in enumerate(sections):
            by_sec[sec].append(i)

        per_sentence = torch.zeros_like(sent_vecs)
        sec_vecs = []
        for sec, idxs in by_sec.items():
            idxs = list(idxs)
            pool = sent_vecs[idxs].mean(dim=0)  # (hidden,)
            st = sec_types[idxs[0]] if idxs else "General"
            st_id = torch.tensor(self.sec_type2id.get(st, 0), dtype=torch.long)
            st_emb = self.sec_type_emb(st_id).to(sent_vecs.device)
            v = self.proj(pool + st_emb)
            sec_vecs.append(v)
            for i in idxs:
                per_sentence[i] = v

        if sec_vecs:
            m = torch.stack(sec_vecs, dim=0).unsqueeze(0)  # (1, S, hidden)
            attn_out, _ = self.cross(m, m, m)  # (1, S, hidden)
            doc_vec = attn_out.mean(dim=1).squeeze(0)  # (hidden,)
        else:
            doc_vec = torch.zeros(self.hidden)

        return per_sentence, doc_vec


# -------------------------
# MTL Hybrid model
# -------------------------
class MTLHybrid(nn.Module):
    """
    Fuse sentence vector (sv), section vector (cv), ontology vector (ov), doc vector (dv)
    and predict sentiment and tone.
    """
    def __init__(self, hidden: int = None, onto_dim: int = 64):
        super().__init__()
        h = hidden or _hidden_size
        self.hidden = h
        self.onto_emb = nn.Embedding(len(ONTO_NODES_FULL) + 1, onto_dim)
        self.onto_proj = nn.Linear(onto_dim, h)
        self.fuse = nn.Sequential(
            nn.Linear(h * 4, h),
            nn.Tanh(),
            nn.Dropout(0.2)
        )
        self.sent_head = nn.Linear(h, 3)
        self.tone_head = nn.Linear(h, 4)

    def forward(self, sv: torch.Tensor, cv: torch.Tensor, ov: torch.Tensor, dv: torch.Tensor):
        """
        sv: (N, h) sentence vectors
        cv: (N, h) section vectors (per sentence)
        ov: (N, h) ontology projected vectors
        dv: (h,) or (1, h) document vector
        """
        if dv.dim() == 1:
            dv = dv.unsqueeze(0)  # (1, h)
        dv_expanded = dv.repeat(sv.shape[0], 1)
        z = torch.cat([sv, cv, ov, dv_expanded], dim=1)  # (N, h*4)
        hz = self.fuse(z)
        return self.sent_head(hz), self.tone_head(hz), hz


# -------------------------
# Helpers to create ontology vectors
# -------------------------
def make_ontology_vectors(aspect_lists: List[List[str]], model: Optional[MTLHybrid] = None) -> torch.Tensor:
    """
    Given list of aspect lists per sentence, produce projected ontology vectors (N, hidden).
    If an aspect not found -> use the last index (padding id).
    """
    if model is None:
        # create a lightweight projection (random init) to avoid dependency
        temp_model = MTLHybrid(hidden=_hidden_size, onto_dim=64)
    else:
        temp_model = model

    node2id = {n: i for i, n in enumerate(ONTO_NODES_FULL)}
    embeds = []
    for lst in aspect_lists:
        ids = [node2id.get(a, len(ONTO_NODES_FULL)) for a in (lst or ["General"])]
        ids_t = torch.tensor(ids, dtype=torch.long)
        with torch.no_grad():
            e = temp_model.onto_emb(ids_t).mean(dim=0)  # (onto_dim,)
            proj = temp_model.onto_proj(e)  # (hidden,)
        embeds.append(proj)
    if embeds:
        return torch.stack(embeds, dim=0)
    else:
        return torch.zeros(0, _hidden_size)


# -------------------------
# Main runner
# -------------------------
def run_hierarchical_hybrid(raw_text: str, epochs: int = 1, tone_weight: float = 1.5, align_weight: float = 0.2):
    """
    Full pipeline:
      - parse -> sentences, sections
      - encode sentences (encode_texts_small)
      - hierarchical encoder -> section vectors + doc vector
      - make ontology vectors from aspects
      - prepare weak labels (polarity/tone)
      - train MTLHybrid (very light)
      - inference -> build df, metrics, plots
    Returns: out_csv, df, fig1, fig2, fig3, metrics_df
    """
    sents = parse_document(raw_text)
    if not sents:
        empty = pd.DataFrame()
        fig = safe_plot(lambda ax: (ax.text(0.5, 0.5, "No data", ha="center"), ax.axis("off")), "Hybrid++")
        app_state["hybrid"] = None
        return None, empty, fig, fig, fig, empty

    texts = [s.text for s in sents]
    sections = [s.section for s in sents]
    sec_types = [s.section_type for s in sents]
    aspects = []
    for t in texts:
        # collect aspects using ASPECT_LEX (simple helper)
        found = [a for a, pats in ASPECT_LEX.items() if any_match(pats, t)]
        aspects.append(found or ["General"])
    onto_paths = ["; ".join([CANON_PATHS.get(a, "General → Misc") for a in lst]) for lst in aspects]

    # encode
    sent_vecs = encode_texts_small(texts)  # tensor (N, hidden)
    if isinstance(sent_vecs, np.ndarray):
        sent_vecs = torch.tensor(sent_vecs, dtype=torch.float32)
    if sent_vecs.dim() == 1:
        sent_vecs = sent_vecs.unsqueeze(0)

    hier = HierarchicalEncoder(hidden=_hidden_size, sec_types=list(set(sec_types)))
    sec_vecs, doc_vec = hier.forward(sent_vecs, sections, sec_types)  # sec_vecs (N, h), doc_vec (h,)

    model = MTLHybrid(hidden=_hidden_size, onto_dim=64)
    # onto vectors (N, hidden)
    onto_vecs = make_ontology_vectors(aspects, model)

    # prepare targets (weak labeling using simple heuristics)
    sent_map = {"Negative": 0, "Neutral": 1, "Positive": 2}
    tone_map = {"Commitment": 0, "Action": 1, "Outcome": 2, "Unknown": 3}
    sent_y = torch.tensor([sent_map.get(
        ("Positive" if __import__("re").search(r"(meningkat|improv|achiev|berhasil|improve|enhanc)", t, re.I) else
         ("Negative" if __import__("re").search(r"(tantangan|krisis|risiko|turun|penurunan|decline)", t, re.I) else "Neutral"))
    , None) for t in texts]).long()
    # Above is a compact but safe mapping; simplify below to be clear and robust:
    sent_y = []
    tone_y = []
    for t in texts:
        if __import__("re").search(r"(meningkat|improv|achiev|berhasil|improve|enhanc|strengthen|boost)", t, re.I):
            sent_y.append(2)
        elif __import__("re").search(r"(tantangan|krisis|risiko|turun|penurunan|decline|problem|shortage)", t, re.I):
            sent_y.append(0)
        else:
            sent_y.append(1)
        if __import__("re").search(r"(telah|achieved|resulted|delivered|successfully|tercapai|mencapai)", t, re.I):
            tone_y.append(2)
        elif __import__("re").search(r"(melakukan|implement|adopt|launch|initiated|mengadopsi|menerapkan)", t, re.I):
            tone_y.append(1)
        elif __import__("re").search(r"(berkomitmen|commitment|we are committed|menargetkan|target|aim to)", t, re.I):
            tone_y.append(0)
        else:
            tone_y.append(3)
    sent_y = torch.tensor(sent_y, dtype=torch.long)
    tone_y = torch.tensor(tone_y, dtype=torch.long)

    # train MTLHybrid (light, CPU-friendly)
    model = model.to(DEVICE)
    ce = nn.CrossEntropyLoss()
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=3e-4)

    model.train()
    for _ in range(max(1, int(epochs))):
        opt.zero_grad()
        sent_pred, tone_pred, _ = model(sent_vecs, sec_vecs, onto_vecs, doc_vec)
        loss = ce(sent_pred, sent_y) + tone_weight * ce(tone_pred, tone_y)
        # alignment loss: cosine between sent_vecs and onto_vecs
        cos = torch.cosine_similarity(sent_vecs, onto_vecs, dim=1)
        loss = loss + align_weight * (1.0 - cos.mean())
        loss.backward(retain_graph=True)
        opt.step()

    # inference
    model.eval()
    with torch.no_grad():
        sent_pred_final, tone_pred_final, _ = model(sent_vecs, sec_vecs, onto_vecs, doc_vec)
        ps = sent_pred_final.argmax(dim=1).cpu().numpy()
        pt = tone_pred_final.argmax(dim=1).cpu().numpy()
        align_arr = torch.cosine_similarity(sent_vecs, onto_vecs, dim=1).cpu().numpy()

    sent_map_inv = {0: "Negative", 1: "Neutral", 2: "Positive"}
    tone_map_inv = {0: "Commitment", 1: "Action", 2: "Outcome", 3: "Unknown"}

    df = pd.DataFrame({
        "Sentence_ID": [s.idx for s in sents],
        "Section": sections,
        "Section_Type": sec_types,
        "Sentence_Text": texts,
        "Sentiment_Pred": [sent_map_inv.get(int(x), "Neutral") for x in ps],
        "Tone_Pred": [tone_map_inv.get(int(x), "Unknown") for x in pt],
        "Ontology_Alignment": align_arr,
        "Ontology_Path": onto_paths
    })

    # Metrics
    ont_consistency = float((df["Ontology_Path"] != "General → Misc").mean())
    s_map_val = {"Negative": -1, "Neutral": 0, "Positive": 1}
    commit_vals = df[df["Tone_Pred"] == "Commitment"]["Sentiment_Pred"].map(s_map_val).dropna().values
    outcome_vals = df[df["Tone_Pred"] == "Outcome"]["Sentiment_Pred"].map(s_map_val).dropna().values
    commit = float(commit_vals.mean()) if commit_vals.size > 0 else 0.0
    outcome = float(outcome_vals.mean()) if outcome_vals.size > 0 else 1e-6
    gdi = commit / (outcome if abs(outcome) > 1e-6 else 1e-6)

    metrics = pd.DataFrame([
        ["Ontology Consistency", round(ont_consistency, 4)],
        ["Greenwashing Index", round(float(gdi), 4)],
        ["N Sentences", len(df)],
        ["Sections", df["Section"].nunique()]
    ], columns=["Metric", "Value"])

    # prediction scores (softmax confidence)
    with torch.no_grad():
        s_scores = sent_pred_final.softmax(dim=1).max(dim=1).values.cpu().numpy()
        t_scores = tone_pred_final.softmax(dim=1).max(dim=1).values.cpu().numpy()

    df["sentiment_pred"] = ps
    df["sentiment_score"] = s_scores
    df["tone_pred"] = pt
    df["tone_score"] = t_scores

    out_csv = os.path.join(tempfile.gettempdir(), "esg_hier_mtl_hybrid.csv")
    df.to_csv(out_csv, index=False, encoding="utf-8-sig")

    # persist artifacts for explainability
    app_state["hybrid"] = {
        "df": df,
        "sent_vecs": sent_vecs.detach().cpu().numpy(),
        "onto_vecs": onto_vecs.detach().cpu().numpy() if isinstance(onto_vecs, torch.Tensor) else onto_vecs,
        "sections": sections,
        "csv": out_csv,
        "model": model
    }

    # Visualizations using safe_plot + plotly for scatter helper
    def plot_tone_sent(ax):
        if df.empty:
            ax.text(0.5, 0.5, "No data", ha="center")
            ax.axis("off")
        else:
            pd.crosstab(df["Tone_Pred"], df["Sentiment_Pred"]).plot(kind="bar", stacked=True, ax=ax)
            ax.set_ylabel("Count")

    def plot_align(ax):
        if df.empty:
            ax.text(0.5, 0.5, "No sentences", ha="center")
            ax.axis("off")
        else:
            ax.hist(df["Ontology_Alignment"], bins=10)
            ax.set_xlabel("Cosine Similarity")

    def plot_sec(ax):
        if df.empty or df["Section"].nunique() == 0:
            ax.text(0.5, 0.5, "No sections", ha="center")
            ax.axis("off")
        else:
            pd.crosstab(df["Section"], df["Tone_Pred"]).plot(kind="bar", ax=ax, rot=45)
            ax.set_ylabel("Count")

    fig1 = safe_plot(plot_tone_sent, "Tone × Sentiment")
    fig2 = safe_plot(plot_align, "Ontology Alignment (cosine)")
    fig3 = safe_plot(plot_sec, "Tone Distribution by Section")

    return out_csv, df, fig1, fig2, fig3, metrics


# -------------------------
# Explain helpers
# -------------------------
def explain_hybrid_sentence(sentence_text: str):
    state = app_state.get("hybrid")
    if not state:
        return {"error": "Hybrid model not run yet."}
    df = state.get("df", pd.DataFrame())
    if df.empty:
        return {"error": "Hybrid model has no sentences."}

    # match by exact text (strip)
    row = df[df["Sentence_Text"].str.strip() == sentence_text.strip()]
    if row.empty:
        row = df.head(1)
    if row.empty:
        return {"error": "Hybrid model has no sentences."}

    align = float(row["Ontology_Alignment"].iloc[0])
    section = row["Section"].iloc[0]
    onto_path = row["Ontology_Path"].iloc[0]

    sections = state.get("sections", [])
    sent_vecs = state.get("sent_vecs", np.zeros((0, _hidden_size)))
    sec_influence = {}
    for i, sec in enumerate(sections):
        sec_influence.setdefault(sec, []).append(float(np.linalg.norm(sent_vecs[i])) if i < len(sent_vecs) else 0.0)
    sec_summary = {k: float(np.mean(v)) for k, v in sec_influence.items()}
    influence_score = sec_summary.get(section, 0.0)

    return {
        "ontology_alignment": align,
        "section_influence": influence_score,
        "section_name": section,
        "ontology_path": onto_path
    }


def plot_ontology_scatter(state: dict):
    """
    Build a Plotly scatter of sentence embeddings (PCA -> 2D) colored by alignment,
    with overlayed ontology node positions.
    """
    try:
        import plotly.express as px
        import plotly.graph_objects as go
    except Exception:
        return None

    df = state.get("df")
    sent_vecs = state.get("sent_vecs")
    onto_vecs = state.get("onto_vecs")
    if df is None or sent_vecs is None or onto_vecs is None:
        return None

    sent_vecs = np.asarray(sent_vecs)
    onto_vecs = np.asarray(onto_vecs)
    # PCA to 2D
    from sklearn.decomposition import PCA
    all_emb = np.vstack([sent_vecs, onto_vecs])
    pca = PCA(n_components=2)
    proj = pca.fit_transform(all_emb)
    sN = sent_vecs.shape[0]
    sent_proj = proj[:sN]
    onto_proj = proj[sN:]

    px_df = pd.DataFrame(sent_proj, columns=["x", "y"])
    px_df["text"] = df["Sentence_Text"].values
    px_df["alignment"] = df["Ontology_Alignment"].values
    fig = px.scatter(px_df, x="x", y="y", color="alignment", hover_data=["text"],
                     title="Sentence embeddings (PCA) colored by ontology alignment")
    # add ontology nodes (limit to first 30 for clarity)
    for i, onto in enumerate(ONTO_NODES_FULL[:min(30, len(ONTO_NODES_FULL))]):
        fig.add_trace(go.Scatter(x=[onto_proj[i, 0]], y=[onto_proj[i, 1]], mode="markers+text",
                                 marker=dict(symbol="x", size=8), text=[onto], textposition="top center", showlegend=False))
    return fig
```

## 📁 `core/lexicons.py`

```python
# -*- coding: utf-8 -*-
"""
core/lexicons.py
Lexical resources and ontology mappings for ESG ABSA Framework.
Includes aspect keywords, tone markers, sentiment indicators,
and canonical ontology paths.
"""

import regex as re

# ==========================================================
# ESG ASPECT LEXICON
# ==========================================================

ASPECT_LEX = {
    # Economic / Operational
    "Supply Chain": [r"rantai pasok", r"supply chain", r"disrupsi", r"logistik"],
    "Integrated Supply Chain": [r"terintegrasi", r"integrated system"],
    "Operational Efficiency": [
        r"efisiensi operasional", r"efisiensi", r"otomatisasi",
        r"digitalisasi", r"productivity", r"automation"
    ],
    "Capacity Expansion": [r"kapasitas produksi", r"kapasitas", r"expanding", r"new facility"],
    "Value Chain": [r"rantai nilai", r"value chain"],
    "Food Security": [r"ketahanan pangan", r"food security", r"protein"],
    "Rural Economy": [r"ekonomi pedesaan", r"rural economy"],
    "Self-sufficiency": [r"kemandirian", r"self-sufficien", r"local sourcing"],

    # Social
    "Local Partnership": [r"petani lokal", r"kemitraan", r"mitra", r"partnership"],
    "Community Welfare": [r"masyarakat", r"community", r"csr", r"kesejahteraan"],
    "Education Support": [r"pendidikan", r"education", r"literasi"],
    "Worker Safety": [r"lingkungan kerja", r"workplace", r"safety", r"pekerja"],

    # Environmental
    "Energy Efficiency": [r"energi", r"efisiensi energi", r"renewable"],
    "Environmental Preservation": [r"lingkungan", r"preservation", r"biodiversity"],
    "Emission Reduction": [r"emisi", r"gas rumah kaca", r"carbon", r"net zero"],

    # Governance
    "Governance/Transparency": [r"transparansi", r"whistleblowing", r"tata kelola", r"ethics"],
    "Compliance": [r"aturan", r"regulasi", r"compliance", r"policy", r"standar"],
    "Sustainability Strategy": [r"strategi keberlanjutan", r"sustainability strategy"],

    # General fallback
    "General": [r"keberlanjutan", r"sustainability", r"strategi", r"program"]
}


# ==========================================================
# CANONICAL ONTOLOGY PATHS
# ==========================================================

CANON_PATHS = {
    "Supply Chain": "Economic → Operational → Supply Chain",
    "Integrated Supply Chain": "Economic → Operational → Integrated Supply Chain",
    "Operational Efficiency": "Economic → Operational → Efficiency",
    "Capacity Expansion": "Economic → Operational → Capacity Expansion",
    "Value Chain": "Economic → Operational → Value Chain",
    "Food Security": "Economic → Food Security",
    "Rural Economy": "Economic → Community → Rural Economy",
    "Self-sufficiency": "Economic → Operational → Integrated Supply Chain",
    "Local Partnership": "Social → Partnership",
    "Community Welfare": "Social → Welfare",
    "Education Support": "Social → Education",
    "Worker Safety": "Social → Worker Safety",
    "Energy Efficiency": "Environmental → Energy Efficiency",
    "Environmental Preservation": "Environmental → Preservation",
    "Emission Reduction": "Environmental → Emission Reduction",
    "Governance/Transparency": "Governance → Transparency",
    "Compliance": "Governance → Compliance",
    "Sustainability Strategy": "Governance → Strategy",
    "General": "General → Misc"
}


# ==========================================================
# SENTIMENT POLARITY KEYWORDS
# ==========================================================

POS_WORDS = [
    r"meningkat", r"berkurang", r"memastikan", r"mampu", r"positif",
    r"improve", r"strengthen", r"boost", r"enhanc", r"achiev",
    r"empower", r"support", r"expand", r"sustain", r"berhasil"
]

NEG_WORDS = [
    r"tantangan", r"gejolak", r"krisis", r"disrupsi", r"turun", r"penurunan",
    r"decline", r"problem", r"constraint", r"slow", r"shortage", r"risiko", r"obstacle"
]


# ==========================================================
# TONE MARKERS
# ==========================================================

COMMITMENT_MARK = [
    r"berkomitmen", r"commitment", r"kami yakin",
    r"will", r"menargetkan", r"target", r"aim to", r"dedicated to"
]

ACTION_MARK = [
    r"melakukan", r"mengadopsi", r"menerapkan", r"implement",
    r"adopt", r"launch", r"conduct", r"initiated"
]

OUTCOME_MARK = [
    r"telah", r"achieved", r"has been", r"successfully",
    r"resulted in", r"delivered", r"obtained", r"tercapai", r"mencapai"
]


# ==========================================================
# HELPER: MATCH FUNCTION
# ==========================================================

def any_match(patterns, text: str) -> bool:
    """Returns True if any regex pattern matches the given text."""
    return any(re.search(p, text.lower()) for p in patterns)
```

## 📁 `core/rule_based.py`

```python
# -*- coding: utf-8 -*-
"""
core/rule_based.py
Rule-based RQ1–RQ3 pipeline for ESG ABSA.
Uses lexicons and utils to parse text, extract aspects, tone, polarity,
map to ontology paths, save CSV outputs, and produce a safe plot.
"""

import os
import regex as re
import tempfile
from collections import defaultdict
from typing import List, Dict

import pandas as pd

from .utils import parse_document, safe_plot
from .lexicons import ASPECT_LEX, CANON_PATHS, POS_WORDS, NEG_WORDS, COMMITMENT_MARK, ACTION_MARK, OUTCOME_MARK, any_match
from .app_state import app_state


# -------------------------
# Basic helpers (rule-based)
# -------------------------
def collect_aspects(text: str) -> List[str]:
    """Return list of aspect labels that match the sentence (uses ASPECT_LEX)."""
    labs = [label for label, pats in ASPECT_LEX.items() if any_match(pats, text)]
    return labs or ["General"]


def polarity_basic(text: str) -> str:
    """Simple polarity heuristic using POS_WORDS and NEG_WORDS."""
    pos = any_match(POS_WORDS, text)
    neg = any_match(NEG_WORDS, text)
    if pos and not neg:
        return "Positive"
    if neg and not pos:
        return "Negative"
    return "Neutral"


def tone_basic(text: str) -> str:
    """Simple tone categorization: Outcome > Action > Commitment > Unknown."""
    if any_match(OUTCOME_MARK, text):
        return "Outcome"
    if any_match(ACTION_MARK, text):
        return "Action"
    if any_match(COMMITMENT_MARK, text):
        return "Commitment"
    return "Unknown"


# -------------------------
# RQ-specific rule wrappers
# -------------------------
def rq1_sentence_only(sents: List) -> Dict[int, Dict]:
    out = {}
    for s in sents:
        out[s.idx] = {"aspect": collect_aspects(s.text), "sentiment": polarity_basic(s.text)}
    return out


def rq1_hierarchical(sents: List) -> Dict[int, Dict]:
    """Apply a simple section-aware correction (e.g., challenge sections may neutralize positive claims)."""
    out = {}
    by_sec = defaultdict(list)
    for s in sents:
        by_sec[s.section].append(s)
    for sec, group in by_sec.items():
        for s in group:
            base_sent = polarity_basic(s.text)
            # domain-specific correction example
            if "TANTANGAN" in sec.upper() and base_sent == "Positive":
                base_sent = "Neutral"
            out[s.idx] = {"aspect": collect_aspects(s.text), "sentiment": base_sent}
    return out


def rq2_tone_and_sentiment(sents: List) -> Dict[int, Dict]:
    out = {}
    for s in sents:
        t = tone_basic(s.text)
        sent = polarity_basic(s.text)
        # simple rules to combine tone + sentiment
        if t == "Commitment" and sent == "Positive":
            sent = "Neutral"
        elif t == "Action" and sent == "Neutral":
            sent = "Positive"
        out[s.idx] = {"aspect": collect_aspects(s.text), "sentiment": sent, "tone": t}
    return out


def rq3_ontology(preds: Dict[int, Dict], sents: List) -> Dict[int, Dict]:
    out = {}
    for s in sents:
        p = preds[s.idx]
        paths = [CANON_PATHS.get(a, "General → Misc") for a in p.get("aspect", [])]
        # copy and attach ontology paths
        entry = {"aspect": p.get("aspect", []), "sentiment": p.get("sentiment"), "tone": p.get("tone")}
        entry["ontology_paths"] = paths
        out[s.idx] = entry
    return out


# -------------------------
# Explain helper
# -------------------------
def explain_rule_based_sentence(sentence_text: str) -> List[str]:
    """
    Return a list of lexical triggers (short strings) that explain why the rule-based system
    picked certain aspects, tones, or polarity for the given sentence.
    """
    expl = []
    # aspects
    for aspect, pats in ASPECT_LEX.items():
        for p in pats:
            try:
                if re.search(p, sentence_text, re.I):
                    expl.append(f"Aspect '{aspect}' matched /{p}/")
            except re.error:
                # skip invalid regex pattern
                continue

    # polarity triggers
    for p in POS_WORDS:
        if re.search(p, sentence_text, re.I):
            expl.append(f"Positive trigger /{p}/")
    for p in NEG_WORDS:
        if re.search(p, sentence_text, re.I):
            expl.append(f"Negative trigger /{p}/")

    # tone triggers
    for p in COMMITMENT_MARK:
        if re.search(p, sentence_text, re.I):
            expl.append(f"Commitment trigger /{p}/")
    for p in ACTION_MARK:
        if re.search(p, sentence_text, re.I):
            expl.append(f"Action trigger /{p}/")
    for p in OUTCOME_MARK:
        if re.search(p, sentence_text, re.I):
            expl.append(f"Outcome trigger /{p}/")

    return expl or ["No explicit lexical triggers found."]


# -------------------------
# Main runner
# -------------------------
def run_rule_based(raw_text: str):
    """
    Run the full rule-based pipeline, persist CSV to temp folder, store artifacts in app_state,
    and return (csv_path, dataframe, matplotlib_figure).
    """
    sents = parse_document(raw_text)
    # RQ1 baseline / hierarchical
    pb = rq1_sentence_only(sents)
    ph = rq1_hierarchical(sents)
    pt = rq2_tone_and_sentiment(sents)
    po = rq3_ontology(ph, sents)

    rows = []
    for s in sents:
        b = pb.get(s.idx, {})
        h = ph.get(s.idx, {})
        t = pt.get(s.idx, {})
        o = po.get(s.idx, {})
        rows.append({
            "Sentence_ID": s.idx,
            "Section": s.section,
            "Section_Type": s.section_type,
            "Language": s.lang,
            "Sentence_Text": s.text,
            "RQ1_Baseline_Aspect": ", ".join(b.get("aspect", [])),
            "RQ1_Baseline_Sentiment": b.get("sentiment", ""),
            "RQ1_Hierarchical_Aspect": ", ".join(h.get("aspect", [])),
            "RQ1_Hierarchical_Sentiment": h.get("sentiment", ""),
            "RQ2_Tone": t.get("tone", ""),
            "RQ2_Sentiment": t.get("sentiment", ""),
            "RQ3_Ontology_Aspect": ", ".join(o.get("aspect", [])),
            "RQ3_Ontology_Path": "; ".join(o.get("ontology_paths", [])),
        })

    df = pd.DataFrame(rows)

    def _plot(ax):
        if df.empty:
            ax.text(0.5, 0.5, "No data", ha="center")
            ax.axis("off")
            return
        # compare baseline vs hierarchical sentiments
        melt = df.melt(value_vars=["RQ1_Baseline_Sentiment", "RQ1_Hierarchical_Sentiment"],
                       var_name="Model", value_name="Sentiment")
        (melt.groupby(["Model", "Sentiment"]).size()
             .unstack(fill_value=0).plot(kind="bar", ax=ax))
        ax.set_ylabel("Count")

    fig = safe_plot(_plot, "RQ1: Baseline vs Hierarchical (counts)")

    out_csv = os.path.join(tempfile.gettempdir(), "esg_rule_based_outputs.csv")
    df.to_csv(out_csv, index=False, encoding="utf-8-sig")

    # persist for explainability dashboard
    app_state["rule"] = {"df": df, "csv": out_csv}

    return out_csv, df, fig
```

## 📁 `core/utils.py`

```python
# -*- coding: utf-8 -*-
"""
core/utils.py
Utility functions and shared data structures for the ESG ABSA framework.
Includes text parsing, language detection, and safe plotting helpers.
"""

import regex as re
import os
from dataclasses import dataclass
from typing import List
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ======================
# Data Structure
# ======================

@dataclass
class Sentence:
    """Represents a parsed sentence with metadata."""
    text: str
    idx: int
    section: str
    section_type: str
    lang: str


# ======================
# Section Mapping
# ======================

SECTION_MAP = {
    "TANTANGAN DAN RESPONS TERHADAP ISU KEBERLANJUTAN": "General",
    "KINERJA EKONOMI": "Economic",
    "KINERJA LINGKUNGAN": "Environmental",
    "KINERJA SOSIAL": "Social",
    "TATA KELOLA": "Governance",
    "STRATEGI KEBERLANJUTAN": "Strategy",
}


# ======================
# Language Detection
# ======================

def detect_lang(s: str) -> str:
    """
    Detects whether the sentence is more likely Indonesian ('id') or English ('en')
    using basic lexical cues.
    """
    if re.search(r"\b(we|our|the|and|of|to|in|a|on)\b", s.lower()):
        if re.search(r"\b(kami|yang|untuk|dan|dengan|pada|di|ke)\b", s.lower()):
            return "id"
        return "en"
    return "id"


# ======================
# Parsing Logic
# ======================

def parse_document(raw: str) -> List[Sentence]:
    """
    Parses a raw ESG report text into structured sentence objects.

    Each sentence is tagged with:
      - section title (from '## ' headers if available)
      - section type (Economic, Social, etc.)
      - detected language ('en' or 'id')
    """
    blocks = re.split(r"\n(?=## )", raw.strip()) if "## " in raw else [raw]
    sentences = []
    sid = 0

    for block in blocks:
        if "## " in block:
            m = re.match(r"## ([^\n]+)\n?(.*)", block, flags=re.S)
            if m:
                header = m.group(1).strip()
                body = (m.group(2) or "").strip()
            else:
                header, body = "General", block
        else:
            header, body = "General", block

        section_type = SECTION_MAP.get(header.upper(), "General")

        # Split into sentences
        parts = re.split(r"(?<=[\.\?!])\s+(?=[A-ZÀ-ÿK])|[\n•\-;]", body)
        for part in parts:
            text = (part or "").strip()
            if len(text) < 4:
                continue
            sentences.append(Sentence(text, sid, header, section_type, detect_lang(text)))
            sid += 1

    return sentences


# ======================
# Safe Plotting
# ======================

def safe_plot(plot_fn, title: str):
    """
    Safely generates matplotlib figures, even if the plotting function fails.

    Args:
        plot_fn (callable): A function that takes one argument (the matplotlib axis)
        title (str): The title for the figure

    Returns:
        matplotlib.figure.Figure
    """
    try:
        fig = plt.figure(figsize=(6, 4))
        ax = plt.gca()
        plot_fn(ax)
        plt.title(title)
        plt.tight_layout()
        return fig
    except Exception as e:
        fig = plt.figure(figsize=(4, 2))
        plt.text(0.5, 0.5, f"Plot error: {e}", ha="center", va="center")
        plt.axis("off")
        return fig
```

## 📁 `dummy_sentences.csv`

```csv
Sentence_ID,Sentence_Text,Section,Section_Type
0,"This is a dummy sentence about the economy.",Economic,Economic
1,"Another example sentence for environmental concerns.",Environmental,Environmental
2,"A third sentence discussing social impact.",Social,Social
3,"Governance and transparency are important.",Governance,Governance
4,"This sentence is about general sustainability.",General,General
```

## 📁 `requirements.txt`

```
# Core utilities
numpy>=1.26.0
pandas>=2.2.0
scipy>=1.12.0

# Visualization
matplotlib>=3.8.0
plotly>=5.22.0

# ML / NLP
scikit-learn>=1.5.0
transformers>=4.44.0
torch>=2.3.0
tokenizers>=0.19.0

# Gradio UI
gradio>=4.37.0

# Optional explainability / decomposition
sentencepiece>=0.2.0
protobuf>=5.27.0

# For multilingual tokenization (DistilBERT / mBERT)
accelerate>=0.32.0

# To suppress warnings cleanly
packaging>=24.0

# Optional: tqdm, if you want progress bars during training
tqdm>=4.66.0

# Text & language utilities (used implicitly in regex, etc.)
regex
```
