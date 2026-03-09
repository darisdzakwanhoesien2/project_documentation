# 📦 Full Code Dump — `esg_project/esg_stock`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
esg_stock_app/
│
├── app.py                     # 🌐 Streamlit dashboard (sentiment × ESG × stock)
│
├── data/
│   ├── esg_scores.csv                      # simulated ESG dataset
│   ├── stock_prices.csv                    # stock pricing dataset
│   ├── merged_esg_stock.csv                # merged ESG + stock data
│   ├── news_sentiment_raw.csv              # ✅ full textual dataset (you asked for)
│   ├── news_sentiment_raw_scored.csv       # sentiment outputs (VADER/FinBERT/RoBERTa/DeBERTa)
│   ├── news_sentiment_weighted.csv         # daily aggregated weighted sentiment
│   └── sentiment_run_snapshot.json         # metadata of latest model run
│
├── modules/
│   ├── data_loader.py                      # handles CSV loading and validation
│   ├── preprocessor.py                     # merges ESG + stock datasets
│   ├── sentiment_multimode_sota.py         # sentiment scoring (4 modes × 3 text levels)
│   ├── sentiment_aggregator.py             # weighted daily aggregation
│   ├── visualization.py                    # optional — reusable charts
│   └── correlation.py                      # correlation analysis helpers
│
├── requirements.txt
└── README.md



# Step 1 — Analyze sentiment using all models
python -m modules.sentiment_multimode_sota

# Step 2 — Aggregate daily weighted sentiment
python -m modules.sentiment_aggregator

# Step 3 — Launch Streamlit dashboard
streamlit run app.py

# esg_stock_correlation
# esg_stock_correlation
# esg_stock_correlation
```

## 📁 `app.py`

```python
# app.py
import streamlit as st
import pandas as pd
import numpy as np
import os
import time
from datetime import datetime
# app.py (top part)
import nltk

nltk.download('vader_lexicon')
nltk.download('punkt')

# Import internal pipeline modules
from modules.sentiment_multimode_sota import compute_sentiment, save_results, save_metadata
from modules.sentiment_aggregator import aggregate_weighted_sentiment

# -----------------------------
# Config and setup
# -----------------------------
st.set_page_config(layout="wide", page_title="ESG × Stock × Sentiment Dashboard")

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
RAW_NEWS = os.path.join(DATA_DIR, "news_sentiment_raw.csv")
SCORED_NEWS = os.path.join(DATA_DIR, "news_sentiment_raw_scored.csv")
WEIGHTED_NEWS = os.path.join(DATA_DIR, "news_sentiment_weighted.csv")
MERGED_ESG = os.path.join(DATA_DIR, "merged_esg_stock.csv")

# -----------------------------
# Title
# -----------------------------
st.title("🌍 ESG × Stock × Sentiment — Automated Workflow Dashboard")
st.markdown("Run full analysis pipeline — from sentiment scoring to visualization — directly inside Streamlit.")

# -----------------------------
# Sidebar Workflow Controller
# -----------------------------
st.sidebar.header("⚙️ Workflow Controls")
run_sentiment = st.sidebar.button("1️⃣ Run Sentiment Analysis")
run_aggregate = st.sidebar.button("2️⃣ Run Weighted Aggregation")
refresh_dashboard = st.sidebar.button("🔄 Refresh Dashboard Data")

modes_selected = st.sidebar.multiselect(
    "Select Sentiment Models",
    options=["vader", "finbert", "roberta"],
    default=["vader", "finbert", "roberta"],
)

# -----------------------------
# Step 1 — Run Sentiment Analysis
if run_sentiment:
    st.subheader("🧠 Step 1 — Running Sentiment Analysis")
    if not os.path.exists(RAW_NEWS):
        st.error("Missing `news_sentiment_raw.csv`. Please create it first in /data.")
        st.stop()

    import pandas as pd
    df_news = pd.read_csv(RAW_NEWS, sep=',', quotechar='"', on_bad_lines='warn')
    progress = st.progress(0)
    st.info(f"Loaded {len(df_news)} articles. Beginning multi-model sentiment scoring...")

    start_time = time.time()
    with st.spinner("Running multi-model sentiment analysis..."):
        scored_df = compute_sentiment(df_news, modes=modes_selected)
        save_results(scored_df)
        save_metadata(modes_selected)
        progress.progress(100)

    elapsed = time.time() - start_time
    st.success(f"✅ Sentiment analysis completed in {elapsed:.1f} seconds!")
    st.session_state["sentiment_done"] = True

# -----------------------------
# Step 2 — Weighted Aggregation
# -----------------------------
if run_aggregate:
    st.subheader("⚖️ Step 2 — Aggregating Weighted Sentiment")
    if not os.path.exists(SCORED_NEWS):
        st.error("Missing `news_sentiment_raw_scored.csv`. Run Step 1 first.")
        st.stop()

    with st.spinner("Computing reliability-weighted daily averages..."):
        aggregated_df = aggregate_weighted_sentiment(
            input_file="news_sentiment_raw_scored.csv",
            output_file="news_sentiment_weighted.csv",
        )
        st.success(f"✅ Weighted aggregation complete — {len(aggregated_df)} daily records created.")
        st.session_state["aggregated_done"] = True

# -----------------------------
# Step 3 — Dashboard Visualization
# -----------------------------
if refresh_dashboard or ("aggregated_done" in st.session_state):
    st.subheader("📊 Step 3 — Sentiment & ESG Correlation Dashboard")

    try:
        merged_path = MERGED_ESG
        weighted_path = WEIGHTED_NEWS

        if not os.path.exists(weighted_path):
            st.error("❌ Missing weighted sentiment file. Please run Step 2 first.")
            st.stop()

        df_sent = pd.read_csv(weighted_path, parse_dates=["Date"])
        df_sent["Date"] = pd.to_datetime(df_sent["Date"])
        st.info(f"Loaded {len(df_sent)} sentiment records across {df_sent['Ticker'].nunique()} companies.")

        if os.path.exists(merged_path):
            df_esg = pd.read_csv(merged_path, parse_dates=["Date"])
            df = pd.merge(df_esg, df_sent, on=["Date", "Ticker"], how="left")
            st.success("Merged ESG + Stock + Sentiment data successfully.")
        else:
            df = df_sent.copy()
            st.warning("No merged ESG file found — displaying sentiment-only view.")

        # --- Visualization Section ---
        st.markdown("### 📈 Sentiment and ESG Over Time")

        tickers = sorted(df["Ticker"].dropna().unique())
        ticker_sel = st.selectbox("Select company", tickers)
        df_t = df[df["Ticker"] == ticker_sel].sort_values("Date")

        import plotly.graph_objects as go
        fig = go.Figure()

        if "Close" in df_t.columns:
            df_t["Close_norm"] = df_t["Close"] / df_t["Close"].iloc[0] * 100
            fig.add_trace(go.Scatter(x=df_t["Date"], y=df_t["Close_norm"],
                                     name="Stock Price (Indexed)", line=dict(color="blue")))

        fig.add_trace(go.Scatter(x=df_t["Date"], y=df_t["cross_model_mean_sentiment"],
                                 name="Cross-model Sentiment", yaxis="y2", line=dict(color="green")))
        fig.update_layout(
            title=f"{ticker_sel} — Stock vs Sentiment",
            yaxis2=dict(overlaying="y", side="right", title="Sentiment (-1..1)", range=[-1, 1]),
            xaxis_title="Date"
        )
        st.plotly_chart(fig, use_container_width=True)

        # Correlation Heatmap
        st.markdown("### 🔗 Correlation Matrix (Sentiment × ESG × Stock)")
        num_cols = [c for c in df.columns if df[c].dtype in [np.float64, np.int64]]
        corr = df[num_cols].corr()
        import plotly.express as px
        fig_corr = px.imshow(corr, text_auto=True, color_continuous_scale="RdBu_r", zmin=-1, zmax=1)
        st.plotly_chart(fig_corr, use_container_width=True)

    except Exception as e:
        st.error(f"⚠️ Dashboard Error: {e}")

# -----------------------------
# Notes
# -----------------------------
st.sidebar.markdown("---")
st.sidebar.markdown("✅ **Usage Flow:**")
st.sidebar.markdown("1. Upload or verify `news_sentiment_raw.csv` in /data")
st.sidebar.markdown("2. Click **Run Sentiment Analysis**")
st.sidebar.markdown("3. Click **Run Weighted Aggregation**")
st.sidebar.markdown("4. Click **Refresh Dashboard** to visualize results")
```

## 📁 `modules/correlation.py`

```python
# modules/correlation.py
"""
Correlation Analysis Module
----------------------------
Analyzes the relationships between ESG factors and financial metrics.
Computes overall, sector-level, and rolling correlations, and prepares
Plotly visualizations for the Streamlit app.
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

# ==========================================================
# 1️⃣ Load merged dataset
# ==========================================================
def load_merged_data(filename="merged_esg_stock.csv"):
    path = os.path.join(DATA_DIR, filename)
    df = pd.read_csv(path, parse_dates=["Date"])
    print(f"📈 Loaded merged dataset with {len(df)} rows and {df['Ticker'].nunique()} tickers")
    return df


# ==========================================================
# 2️⃣ Static Correlation Matrix
# ==========================================================
def compute_static_correlation(df, method="pearson"):
    """
    Computes the static correlation between ESG and financial metrics.
    """
    numeric_cols = [
        "Environmental_Score", "Social_Score", "Governance_Score",
        "Overall_ESG_Score", "Daily_Return", "Volatility_30D",
        "RiskAdjustedReturn"
    ]
    corr_matrix = df[numeric_cols].corr(method=method)
    print(f"✅ Computed {method.title()} correlation matrix")
    return corr_matrix


# ==========================================================
# 3️⃣ Rolling (Time-Based) Correlation
# ==========================================================
def compute_rolling_correlation(df, window=90, ticker="AAPL"):
    """
    Computes rolling correlation between ESG and Daily_Return for one ticker.
    Returns a time series of correlation values.
    """
    df_ticker = df[df["Ticker"] == ticker].sort_values("Date")
    result = (
        df_ticker["Overall_ESG_Score"]
        .rolling(window)
        .corr(df_ticker["Daily_Return"])
    )
    corr_df = pd.DataFrame({"Date": df_ticker["Date"], "Rolling_Corr": result})
    print(f"📊 Computed {window}-day rolling correlation for {ticker}")
    return corr_df


# ==========================================================
# 4️⃣ Sector-Level Correlation Summary
# ==========================================================
def compute_sector_correlations(df):
    """
    Aggregates correlations per sector between ESG and stock metrics.
    """
    results = []
    for sector, group in df.groupby("Sector"):
        corr = group[[
            "Overall_ESG_Score", "Daily_Return", "Volatility_30D", "RiskAdjustedReturn"
        ]].corr().loc["Overall_ESG_Score", ["Daily_Return", "Volatility_30D", "RiskAdjustedReturn"]]
        results.append({
            "Sector": sector,
            "Corr_ESG_Return": corr["Daily_Return"],
            "Corr_ESG_Volatility": corr["Volatility_30D"],
            "Corr_ESG_RiskAdjReturn": corr["RiskAdjustedReturn"]
        })
    summary = pd.DataFrame(results)
    print("🏭 Sector-level correlation summary computed")
    return summary


# ==========================================================
# 5️⃣ Visualization: Heatmap
# ==========================================================
def plot_correlation_heatmap(corr_matrix, title="ESG–Financial Correlation Matrix"):
    fig = px.imshow(
        corr_matrix,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="RdBu_r",
        zmin=-1, zmax=1,
        title=title
    )
    fig.update_layout(height=500, margin=dict(l=40, r=40, t=50, b=40))
    return fig


# ==========================================================
# 6️⃣ Visualization: Rolling Correlation Line
# ==========================================================
def plot_rolling_correlation(corr_df, ticker="AAPL", window=90):
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=corr_df["Date"],
        y=corr_df["Rolling_Corr"],
        mode="lines",
        line=dict(width=2),
        name=f"{ticker} {window}-Day Rolling Corr"
    ))
    fig.add_hline(y=0, line_dash="dash", line_color="gray")
    fig.update_layout(
        title=f"Rolling ESG–Return Correlation ({ticker}, {window}-day window)",
        xaxis_title="Date",
        yaxis_title="Correlation",
        height=400
    )
    return fig


# ==========================================================
# 7️⃣ Visualization: Sector Correlation Bar Chart
# ==========================================================
def plot_sector_correlations(summary_df):
    melted = summary_df.melt(id_vars="Sector", var_name="Metric", value_name="Correlation")
    fig = px.bar(
        melted,
        x="Sector",
        y="Correlation",
        color="Metric",
        barmode="group",
        title="Sector-level ESG–Financial Correlations"
    )
    fig.update_layout(height=500, xaxis_tickangle=-45)
    return fig


# ==========================================================
# 8️⃣ Quick Test Runner
# ==========================================================
if __name__ == "__main__":
    print("🚀 Running ESG correlation analysis module...")
    df = load_merged_data()

    pearson_corr = compute_static_correlation(df, method="pearson")
    spearman_corr = compute_static_correlation(df, method="spearman")

    rolling_corr = compute_rolling_correlation(df, ticker="AAPL", window=90)
    sector_summary = compute_sector_correlations(df)

    # Optional: visualize (uncomment if running interactively)
    # fig1 = plot_correlation_heatmap(pearson_corr)
    # fig2 = plot_rolling_correlation(rolling_corr, ticker="AAPL")
    # fig3 = plot_sector_correlations(sector_summary)
    # fig1.show(); fig2.show(); fig3.show()

    print("🎯 Correlation analysis complete.")
```

## 📁 `modules/data_loader.py`

```python
# modules/data_loader.py
import os
import pandas as pd
import yfinance as yf
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

# ----------------------------------------------------------
# 1️⃣ Load ESG data
# ----------------------------------------------------------
def load_esg_data(filename: str = "esg_scores.csv") -> pd.DataFrame:
    """
    Loads ESG scores from a CSV file located in /data directory.
    Returns a pandas DataFrame with standardized column names.
    """
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")
    
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.sort_values(["Ticker", "Date"]).reset_index(drop=True)
    
    return df


# ----------------------------------------------------------
# 2️⃣ Download stock price data using yfinance
# ----------------------------------------------------------
def download_stock_data(ticker: str, start: str = "2020-01-01", end: str = None) -> pd.DataFrame:
    """
    Downloads daily stock data using yfinance API.
    Adds daily returns and volatility columns.
    """
    if end is None:
        end = datetime.now().strftime("%Y-%m-%d")

    df = yf.download(ticker, start=start, end=end)
    if df.empty:
        raise ValueError(f"No data returned for ticker {ticker}")

    df.reset_index(inplace=True)
    df.rename(columns={"Adj Close": "Adj_Close"}, inplace=True)
    df["Ticker"] = ticker
    df["Daily_Return"] = df["Adj_Close"].pct_change()
    df["Volatility_7D"] = df["Daily_Return"].rolling(window=7).std()
    df["Volatility_30D"] = df["Daily_Return"].rolling(window=30).std()

    return df


# ----------------------------------------------------------
# 3️⃣ Save stock data for caching
# ----------------------------------------------------------
def save_stock_data(df: pd.DataFrame, filename: str = "stock_prices.csv"):
    """
    Saves stock data to /data directory.
    """
    path = os.path.join(DATA_DIR, filename)
    df.to_csv(path, index=False)
    print(f"✅ Saved stock data to {path}")


# ----------------------------------------------------------
# 4️⃣ Load cached stock data
# ----------------------------------------------------------
def load_cached_stock_data(filename: str = "stock_prices.csv") -> pd.DataFrame:
    """
    Loads cached stock prices from /data.
    """
    path = os.path.join(DATA_DIR, filename)
    if os.path.exists(path):
        df = pd.read_csv(path, parse_dates=["Date"])
        return df
    else:
        print(f"⚠️ No cached stock data found. Please download first.")
        return pd.DataFrame()
```

## 📁 `modules/preprocessor.py`

```python
# modules/preprocessor.py
"""
Preprocessor Module for ESG–Stock Correlation App
-------------------------------------------------
Aligns, merges, and enriches ESG and stock datasets for analysis.
"""

import pandas as pd
import numpy as np
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

# ==========================================================
# 1️⃣ Load ESG and Stock Data
# ==========================================================
def load_data(esg_file="esg_scores.csv", stock_file="stock_prices.csv"):
    esg_path = os.path.join(DATA_DIR, esg_file)
    stock_path = os.path.join(DATA_DIR, stock_file)

    esg_df = pd.read_csv(esg_path, parse_dates=["Date"])
    stock_df = pd.read_csv(stock_path, parse_dates=["Date"])

    print(f"📄 Loaded ESG data: {len(esg_df)} rows, {esg_df['Ticker'].nunique()} companies")
    print(f"📄 Loaded Stock data: {len(stock_df)} rows, {stock_df['Ticker'].nunique()} companies")

    return esg_df, stock_df


# ==========================================================
# 2️⃣ Temporal Alignment (Expand annual ESG → daily)
# ==========================================================
def align_esg_to_daily(esg_df, stock_df):
    """
    Align ESG scores (annual) to match the daily frequency of stock data.
    Each company's ESG score is forward-filled across trading days.
    """
    daily_records = []
    tickers = sorted(esg_df["Ticker"].unique())

    for ticker in tickers:
        stock_dates = stock_df.loc[stock_df["Ticker"] == ticker, "Date"]
        esg_company = esg_df[esg_df["Ticker"] == ticker].sort_values("Date")

        if esg_company.empty or stock_dates.empty:
            continue

        # Expand ESG data to full daily date range (based on stock dates)
        esg_daily = pd.DataFrame({"Date": stock_dates})
        esg_daily = esg_daily.merge(esg_company, how="left", on="Date")

        # Forward-fill ESG scores until next annual value
        esg_daily = esg_daily.ffill().bfill()
        esg_daily["Ticker"] = ticker
        daily_records.append(esg_daily)

    esg_expanded = pd.concat(daily_records, ignore_index=True)
    print(f"🕓 Expanded ESG data to daily frequency: {len(esg_expanded)} rows")
    return esg_expanded


# ==========================================================
# 3️⃣ Merge ESG + Stock Datasets
# ==========================================================
def merge_esg_stock(esg_df_daily, stock_df):
    """
    Merges daily ESG and stock datasets on Date + Ticker.
    """
    merged = pd.merge(stock_df, esg_df_daily, on=["Date", "Ticker"], how="inner")
    merged.sort_values(["Ticker", "Date"], inplace=True)
    print(f"🔗 Merged dataset: {merged.shape[0]} rows, {merged.shape[1]} columns")
    return merged


# ==========================================================
# 4️⃣ Feature Engineering
# ==========================================================
def add_features(df):
    """
    Adds derived ESG–stock relationship metrics:
    - ESG_Trend (yearly change)
    - ESG_ZScores (sector normalization)
    - RiskAdjustedReturn
    - ESG_Return_Ratio
    """
    # ESG Trend (rolling difference)
    df["ESG_Trend"] = df.groupby("Ticker")["Overall_ESG_Score"].diff()

    # Sector-wise z-score normalization for ESG
    def zscore(x): return (x - x.mean()) / x.std(ddof=0)
    df["E_ZScore"] = df.groupby("Sector")["Environmental_Score"].transform(zscore)
    df["S_ZScore"] = df.groupby("Sector")["Social_Score"].transform(zscore)
    df["G_ZScore"] = df.groupby("Sector")["Governance_Score"].transform(zscore)
    df["ESG_ZScore"] = df.groupby("Sector")["Overall_ESG_Score"].transform(zscore)

    # Risk-adjusted return = return / 30D volatility
    df["RiskAdjustedReturn"] = df["Daily_Return"] / (df["Volatility_30D"] + 1e-6)

    # ESG-Return ratio: how ESG movement scales vs. returns
    df["ESG_Return_Ratio"] = df["ESG_Trend"] / (df["Daily_Return"] + 1e-6)

    # Sector mean ESG for benchmarking
    sector_avg = df.groupby("Sector")["Overall_ESG_Score"].transform("mean")
    df["Sector_ESG_Avg"] = sector_avg
    df["Above_Sector_Avg"] = (df["Overall_ESG_Score"] > sector_avg).astype(int)

    print("⚙️ Added derived ESG-stock metrics and normalization features")
    return df


# ==========================================================
# 5️⃣ Export Clean Dataset
# ==========================================================
def export_clean_data(df, filename="merged_esg_stock.csv"):
    """
    Saves the processed merged dataset to /data.
    """
    out_path = os.path.join(DATA_DIR, filename)
    df.to_csv(out_path, index=False)
    print(f"✅ Clean merged dataset saved to: {out_path}")


# ==========================================================
# 6️⃣ End-to-End Preprocessing Function
# ==========================================================
def preprocess_all():
    """
    Full pipeline:
    - Load ESG + stock data
    - Align ESG to daily frequency
    - Merge and compute features
    - Export cleaned dataset
    """
    esg_df, stock_df = load_data()
    esg_daily = align_esg_to_daily(esg_df, stock_df)
    merged = merge_esg_stock(esg_daily, stock_df)
    enriched = add_features(merged)
    export_clean_data(enriched)
    return enriched


# ==========================================================
# 7️⃣ Run Standalone
# ==========================================================
if __name__ == "__main__":
    print("🚀 Running ESG–Stock preprocessing pipeline...")
    df = preprocess_all()
    print("🎯 Final dataset ready for analysis.")
    print(df.head(5))
```

## 📁 `modules/sentiment_aggregator.py`

```python
# modules/sentiment_aggregator.py
"""
Weighted Daily Sentiment Aggregator
-----------------------------------
Aggregates per-article multi-model sentiment data into
daily ticker-level averages weighted by media_reliability.

Input:
    data/news_sentiment_raw_scored.csv
Output:
    data/news_sentiment_weighted.csv
"""

import os
import pandas as pd
import numpy as np
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


# ==========================================================
# Helper: Weighted average with NaN-safe handling
# ==========================================================
def weighted_avg(values, weights):
    values = np.array(values, dtype=float)
    weights = np.array(weights, dtype=float)
    mask = ~np.isnan(values)
    if mask.sum() == 0 or weights[mask].sum() == 0:
        return np.nan
    return np.average(values[mask], weights=weights[mask])


# ==========================================================
# Core Aggregation Function
# ==========================================================
def aggregate_weighted_sentiment(input_file="news_sentiment_raw_scored.csv",
                                 output_file="news_sentiment_weighted.csv"):
    """
    Aggregate daily weighted sentiment across all models and text fields.
    """
    input_path = os.path.join(DATA_DIR, input_file)
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"❌ Missing {input_file}. Please run sentiment analysis first.")

    df = pd.read_csv(input_path)
    df["Date"] = pd.to_datetime(df["Date"]).dt.normalize()
    df["media_reliability"] = df["media_reliability"].clip(0, 1).fillna(0.7)

    models = ["vader", "finbert", "roberta", "deberta"]
    text_fields = ["headline", "snippet", "full_text"]

    results = []
    grouped = df.groupby(["Date", "Ticker"])

    print(f"🧮 Aggregating {len(df)} articles across {len(grouped)} (Date, Ticker) groups...")

    for (date, ticker), group in grouped:
        weights = group["media_reliability"].values
        record = {
            "Date": date.strftime("%Y-%m-%d"),
            "Ticker": ticker,
            "n_articles": len(group),
            "avg_reliability": float(np.nanmean(weights))
        }

        # Weighted mean sentiment for each text type per model
        for field in text_fields:
            for model in models:
                col = f"{field}_sent_{model}"
                if col in group.columns:
                    record[f"weighted_{field}_{model}"] = weighted_avg(group[col].values, weights)
                else:
                    record[f"weighted_{field}_{model}"] = np.nan

        # Cross-model mean for each text type
        for field in text_fields:
            cols = [f"weighted_{field}_{m}" for m in models]
            vals = [record[c] for c in cols if not pd.isna(record[c])]
            record[f"{field}_mean_all_models"] = np.nanmean(vals) if len(vals) > 0 else np.nan

        # Grand average sentiment (across all text fields and models)
        all_vals = [record[f"{field}_mean_all_models"] for field in text_fields if not pd.isna(record[f"{field}_mean_all_models"])]
        record["cross_model_mean_sentiment"] = np.nanmean(all_vals) if len(all_vals) > 0 else np.nan

        results.append(record)

    out_df = pd.DataFrame(results)
    out_path = os.path.join(DATA_DIR, output_file)
    out_df.to_csv(out_path, index=False)
    print(f"✅ Saved weighted daily sentiment → {out_path}")
    print(f"Records: {len(out_df)}")
    print(out_df.head())
    return out_df


# ==========================================================
# Run standalone
# ==========================================================
if __name__ == "__main__":
    start = datetime.now()
    print("🚀 Starting Weighted Daily Aggregation ...")
    aggregate_weighted_sentiment()
    print(f"✅ Completed in {(datetime.now() - start).seconds} seconds.")
```

## 📁 `modules/sentiment_multimode_sota.py`

```python
# modules/sentiment_multimode_sota.py
"""
============================================================
Sentiment Analysis Module (Multi-Text, Multi-Mode, SOTA)
============================================================

Features:
- Analyzes headline, snippet, and full_text
- Supports multiple sentiment engines:
    1. VADER (Lexicon-based)
    2. FinBERT (Finance domain)
    3. RoBERTa (General short text)
    4. DeBERTa-v3 (SOTA general)
- Produces numeric scores [-1, 1] and categorical labels
- Saves results to: data/news_sentiment_raw_scored.csv
- Records metadata snapshot (run time, models, fields)
"""

import os
import json
import pandas as pd
import numpy as np
from tqdm import tqdm
from datetime import datetime
from transformers import pipeline


# ==========================================================
# Configuration
# ==========================================================
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

# Map of model identifiers
MODEL_MAP = {
    "finbert": "yiyanghkust/finbert-tone",
    "roberta": "cardiffnlp/twitter-roberta-base-sentiment-latest",
}


# ==========================================================
# Helper: VADER
# ==========================================================
def get_vader():
    from nltk.sentiment.vader import SentimentIntensityAnalyzer
    import nltk
    try:
        return SentimentIntensityAnalyzer()
    except Exception:
        nltk.download("vader_lexicon")
        return SentimentIntensityAnalyzer()


def score_vader(text):
    """
    Compute VADER sentiment score for one text.
    Returns float in [-1,1].
    """
    if not text or not isinstance(text, str):
        return np.nan, "neutral"
    s = get_vader().polarity_scores(text)["compound"]
    label = "positive" if s > 0.05 else ("negative" if s < -0.05 else "neutral")
    return s, label


# ==========================================================
# Helper: Transformer Models
# ==========================================================
def load_transformer(model_name):
    """
    Lazy-load a transformer model for sentiment analysis.
    """
    # device=-1 for CPU, device=0 for GPU
    # use_fast=False to avoid issues with some tokenizers
    return pipeline("sentiment-analysis", model=model_name, device=-1, use_fast=False)


def score_transformer(pipe, text):
    """
    Compute transformer sentiment score.
    Normalize to [-1,1] numeric and return label.
    """
    if not text or not isinstance(text, str):
        return np.nan, "neutral"
    try:
        res = pipe(text[:512])[0]
        label = res["label"].lower()
        score = float(res["score"])
        if "pos" in label:
            val = score
        elif "neg" in label:
            val = -score
        else:
            val = 0.0
        return val, label
    except Exception:
        return np.nan, "neutral"


# ==========================================================
# Core Sentiment Function
# ==========================================================
def compute_sentiment(news_df: pd.DataFrame, modes=None):
    """
    Compute sentiment for each text type (headline, snippet, full_text)
    across multiple modes (VADER, FinBERT, RoBERTa).
    """
    if modes is None:
        modes = ["vader", "finbert", "roberta"]

    df = news_df.copy()
    df["Date"] = pd.to_datetime(df["Date"]).dt.normalize()

    # Lazy-load models
    pipes = {}
    for m in modes:
        if m != "vader":
            pipes[m] = load_transformer(MODEL_MAP[m])

    # Sentiment computation loop
    text_fields = ["headline", "snippet", "full_text"]
    for mode in modes:
        print(f"\n🧠 Processing mode: {mode.upper()}")
        for field in text_fields:
            col_score = f"{field}_sent_{mode}"
            col_label = f"{field}_label_{mode}"
            scores, labels = [], []

            for text in tqdm(df[field].fillna("").astype(str), desc=f"{mode}-{field}"):
                if mode == "vader":
                    s, l = score_vader(text)
                else:
                    s, l = score_transformer(pipes[mode], text)
                scores.append(s)
                labels.append(l)

            df[col_score] = scores
            df[col_label] = labels

    print("\n✅ Sentiment computation completed for all modes and fields.")
    return df


# ==========================================================
# Save Outputs and Metadata
# ==========================================================
def save_results(df, filename="news_sentiment_raw_scored.csv"):
    out_path = os.path.join(DATA_DIR, filename)
    df.to_csv(out_path, index=False)
    print(f"💾 Saved sentiment results → {out_path}")
    return out_path


def save_metadata(modes):
    metadata = {
        "run_time": datetime.utcnow().isoformat() + "Z",
        "modes": modes,
        "models": {m: MODEL_MAP.get(m, "vader_builtin") for m in modes},
        "fields": ["headline", "snippet", "full_text"],
        "output_file": "news_sentiment_raw_scored.csv"
    }
    path = os.path.join(DATA_DIR, "sentiment_run_snapshot.json")
    with open(path, "w") as f:
        json.dump(metadata, f, indent=2)
    print(f"📝 Saved run metadata snapshot → {path}")


# ==========================================================
# Main Execution
# ==========================================================
if __name__ == "__main__":
    input_path = os.path.join(DATA_DIR, "news_sentiment_raw.csv")
    if not os.path.exists(input_path):
        raise FileNotFoundError("❌ news_sentiment_raw.csv not found. Please create it first.")

    print("📥 Reading input:", input_path)
    news_df = pd.read_csv(input_path)

    # Run analysis
    modes = ["vader", "finbert", "roberta", "deberta"]
    scored_df = compute_sentiment(news_df, modes=modes)

    # Save outputs
    save_results(scored_df)
    save_metadata(modes)

    print("\n🔹 Preview of sentiment output:")
    print(scored_df.head(2))
```

## 📁 `modules/visualization.py`

```python
# modules/visualization.py
"""
Visualization Module
--------------------
Reusable interactive Plotly/Altair charts for ESG–Stock Correlation App.
Includes ESG distribution plots, sector radar charts, ESG–return trends, and
combined overlays for Streamlit dashboards.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import altair as alt


# ==========================================================
# 1️⃣ ESG Distribution by Sector
# ==========================================================
def plot_esg_distribution(df, score_col="Overall_ESG_Score"):
    """
    Visualize ESG score distribution across sectors.
    """
    fig = px.box(
        df,
        x="Sector",
        y=score_col,
        color="Sector",
        points="all",
        title=f"Distribution of {score_col} by Sector",
    )
    fig.update_layout(height=500, xaxis_tickangle=-30)
    return fig


# ==========================================================
# 2️⃣ ESG vs Stock Return Scatter Plot
# ==========================================================
def plot_esg_vs_return(df, x="Overall_ESG_Score", y="Daily_Return", sector=None):
    """
    Plots relationship between ESG and financial performance (daily returns).
    Optionally filter by sector.
    """
    if sector:
        df = df[df["Sector"] == sector]
        title = f"{x} vs {y} ({sector})"
    else:
        title = f"{x} vs {y} (All Sectors)"

    fig = px.scatter(
        df,
        x=x,
        y=y,
        color="Sector",
        hover_data=["Company", "Ticker", "Country"],
        trendline="ols",
        opacity=0.6,
        title=title,
    )
    fig.update_layout(height=500)
    return fig


# ==========================================================
# 3️⃣ ESG Evolution Over Time (Line Chart)
# ==========================================================
def plot_esg_time_trend(df, ticker="AAPL"):
    """
    Show evolution of ESG score and stock price over time for one ticker.
    """
    df_ticker = df[df["Ticker"] == ticker].sort_values("Date")

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df_ticker["Date"],
        y=df_ticker["Overall_ESG_Score"],
        name="Overall ESG",
        mode="lines",
        line=dict(width=3, color="green")
    ))
    fig.add_trace(go.Scatter(
        x=df_ticker["Date"],
        y=df_ticker["Close"] / df_ticker["Close"].iloc[0] * 100,  # normalize to %
        name="Stock Price (Indexed)",
        mode="lines",
        line=dict(width=2, color="blue", dash="dash")
    ))

    fig.update_layout(
        title=f"ESG and Stock Price Evolution – {ticker}",
        xaxis_title="Date",
        yaxis_title="Normalized Score / Price Index (100 = start)",
        height=450,
        legend_title="Metric"
    )
    return fig


# ==========================================================
# 4️⃣ Sector Radar Chart (E, S, G Balance)
# ==========================================================
def plot_sector_radar(df, sector="Technology"):
    """
    Radar chart showing mean E/S/G scores for one sector.
    """
    df_sector = df[df["Sector"] == sector]
    mean_scores = (
        df_sector[["Environmental_Score", "Social_Score", "Governance_Score"]].mean()
    )

    categories = ["Environmental_Score", "Social_Score", "Governance_Score"]
    values = mean_scores.values.tolist() + [mean_scores.values[0]]  # loop back to start

    fig = go.Figure(data=go.Scatterpolar(
        r=values,
        theta=["E", "S", "G", "E"],
        fill="toself",
        line_color="green",
        opacity=0.7,
    ))
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
        showlegend=False,
        title=f"Average ESG Profile – {sector}",
        height=400
    )
    return fig


# ==========================================================
# 5️⃣ Altair Interactive ESG–Volatility Chart
# ==========================================================
def plot_esg_vs_volatility_altair(df):
    """
    Altair scatterplot showing ESG vs Volatility_30D with interactive tooltip.
    """
    chart = (
        alt.Chart(df)
        .mark_circle(size=60, opacity=0.7)
        .encode(
            x=alt.X("Overall_ESG_Score", title="Overall ESG Score"),
            y=alt.Y("Volatility_30D", title="30-Day Volatility"),
            color="Sector",
            tooltip=["Company", "Ticker", "Sector", "Overall_ESG_Score", "Volatility_30D"],
        )
        .properties(title="ESG vs Volatility (Altair Interactive View)", height=400)
        .interactive()
    )
    return chart


# ==========================================================
# 6️⃣ ESG Trend vs Returns (Dual Axis)
# ==========================================================
def plot_esg_trend_vs_return(df, ticker="AAPL"):
    """
    Shows ESG_Trend and Daily_Return together (dual axis view).
    """
    df_ticker = df[df["Ticker"] == ticker].sort_values("Date")

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df_ticker["Date"],
        y=df_ticker["Daily_Return"],
        name="Daily Return",
        marker_color="blue",
        opacity=0.5
    ))
    fig.add_trace(go.Scatter(
        x=df_ticker["Date"],
        y=df_ticker["ESG_Trend"],
        name="ESG Trend",
        yaxis="y2",
        line=dict(color="green", width=2)
    ))

    fig.update_layout(
        title=f"ESG Trend vs Daily Return – {ticker}",
        xaxis=dict(title="Date"),
        yaxis=dict(title="Daily Return"),
        yaxis2=dict(
            title="ESG Trend",
            overlaying="y",
            side="right",
            showgrid=False
        ),
        legend=dict(x=0.01, y=0.99),
        height=450
    )
    return fig
```

## 📁 `requirements.txt`

```
# --- Core App ---
streamlit>=1.37.0
pandas>=2.1.0
numpy>=1.26.0
matplotlib>=3.8.0
plotly>=5.18.0

# --- Sentiment Analysis (Multimode + SOTA) ---
transformers>=4.43.0
torch>=2.2.0
tokenizers>=0.19.0
sentencepiece>=0.1.99
protobuf>=4.25.0

# --- NLP Basics ---
nltk>=3.9
textblob>=0.17.1

# --- Optional but Useful ---
scikit-learn>=1.4.0
requests>=2.31.0
tqdm>=4.66.0

# --- Safe model handling and caching ---
huggingface-hub>=0.23.0
accelerate>=0.30.0

# --- Visualization and Explainability (optional) ---
shap>=0.44.0
```
