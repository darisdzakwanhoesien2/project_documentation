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
