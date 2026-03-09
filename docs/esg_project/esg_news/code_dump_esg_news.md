# 📦 Full Code Dump — `esg_project/esg_news`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
https://chatgpt.com/c/6963e190-4fd4-832f-9dfb-289e48047835


https://chatgpt.com/c/69513fd8-389c-8325-ab86-7ea99920c674
https://chatgpt.com/c/6964a8e1-7694-832f-bee8-7a7604e9bf80


Yes — you can build a **robust news scraper pipeline** that:

1. **Fetches full article text from `original_links`**
2. **Logs scraping status & errors**
3. **Stores clean text back to CSV / Parquet**
4. **Computes entity-level coverage statistics**
5. **Plugs directly into your existing Streamlit dashboard**

Below is a **production-grade but lightweight design** that fits your current setup.

---

## 1️⃣ Architecture Overview (Recommended)

```
news_scraper/
├── scrape_articles.py        # main scraper
├── cleaners.py               # HTML → clean text
├── entity_analysis.py        # distribution stats
├── logs/
│   └── scraper.log
├── data/
│   ├── news.csv              # input
│   └── news_enriched.csv     # output
```

---

## 2️⃣ Dependencies

```bash
pip install requests beautifulsoup4 newspaper3k tqdm pandas lxml
```

> `newspaper3k` is optional but **very effective for news articles**

---

## 3️⃣ Scraper with Logging (Core)

### `scrape_articles.py`

```python

```

---

## 4️⃣ Entity Distribution Analysis (Offline)

### `entity_analysis.py`

```python

```

---

## 5️⃣ Streamlit Integration (Minimal Changes)

### Add to your app:

```python
if "text" in df.columns:
    st.sidebar.metric(
        "📄 Articles with Full Text",
        df["text"].astype(bool).sum()
    )
```

### Entity coverage chart:

```python
entity_counts = (
    df["entity_tags_str"]
    .dropna()
    .str.split(", ")
    .explode()
    .value_counts()
)

st.bar_chart(entity_counts)
```

---

## 6️⃣ Logs You’ll Get (`logs/scraper.log`)

```
2026-01-05 20:41:12 | INFO | 🚀 Scraper started
2026-01-05 20:41:18 | ERROR | ❌ Failed: https://... | 403 Forbidden
2026-01-05 20:42:02 | INFO | ✅ Scraping finished
```

This makes debugging **very easy** when sources block scraping.

---

## 7️⃣ Optional Upgrades (Highly Recommended)

### ✔ Smarter Scraping

* Use **user-agent rotation**
* Retry logic (3 attempts)
* Timeout handling

### ✔ Storage

* Switch CSV → **Parquet**
* Store raw HTML separately

### ✔ NLP

* NER (spaCy)
* Sentiment per entity
* Temporal entity trends

---

## 8️⃣ Want This Next?

I can:

* 🔁 Convert this into a **Streamlit background worker**
* 📦 Dockerize the scraper + dashboard
* 🧠 Add **entity co-occurrence networks**
* 📈 Add **entity × source × time heatmaps**

Just tell me the next step 👍


Great use case 👍 — this is a **clean, realistic Streamlit data exploration app** for RSS / news-style datasets like Google News exports.

Below is a **complete, production-ready Streamlit app** that:

* Loads your dataset (CSV or JSON)
* Displays a searchable, filterable table
* Shows clickable titles
* Renders **HTML content safely**
* Supports date filtering
* Allows row-level inspection
* Handles missing / noisy fields gracefully

---

## 📁 Expected Data Schema

Your data should contain (CSV or JSON):

```text
title
link
publicationDate
isoDate
ContentHTML
contentSnippet
guid_global_unique_id_identifier
id
original_links
```

---

## 📦 Project Structure

```
news_visualizer/
│
├── app.py
├── requirements.txt
└── data/
    └── news.csv   # or news.json
```

---

## 📜 requirements.txt

```txt
streamlit
pandas
python-dateutil
```

---

## 🧠 Streamlit App (`app.py`)

```python

```

---

## ✨ What This App Gives You

✅ Full-text search (title + snippet)
✅ Date range filtering
✅ Clickable article links
✅ Safe HTML rendering (`ContentHTML`)
✅ Expandable article inspection
✅ Raw data table for export/debugging

---

## 🔮 Optional Enhancements (Next Steps)

If you want, I can help you add:

* 📊 **Timeline charts** (articles per year/month)
* 🧠 **NER / keyword extraction**
* ☁️ **Word clouds**
* 🕸 **Knowledge graph (title ↔ source ↔ entity)**
* 🧾 **Deduplication via GUID**
* 🧪 **ESG / sentiment tagging** (ties nicely to your thesis work)

Just tell me which direction you want to go next.

Perfect — this fits very nicely into a **multi-page Streamlit analytics app** 👍
Below is a **complete, robust “Source & Temporal Distribution + Entity Tagging” page** that you can drop into your app.

This page will give you:

✅ Source distribution (publisher / domain)
✅ Monthly & yearly news distribution
✅ **Entity tag system** (BMTR, MNC, MNCN, etc.)
✅ Auto-tagging based on title + snippet + content
✅ Editable tag dictionary
✅ Filterable & tag-aware table

---

# 📁 Recommended Structure (Streamlit multipage)

```
esg_news/
│
├── app.py                     # main landing page (your existing one)
├── pages/
│   ├── 01_Source_Distribution.py
│
├── data/
│   └── news.csv
```

---

# 🧠 Design Decisions (Important)

### Entity tagging approach

* Rule-based (fast, explainable, reproducible)
* Matches entities in:

  * title
  * contentSnippet
  * ContentHTML
* Supports **multiple tags per article**

This is **exactly what you want before moving to NER / KG**.

---

# 📄 `pages/01_Source_Distribution.py` (COMPLETE CODE)

```python

```

---

# 🧠 What You Get Immediately

✔ Publisher / source dominance
✔ Temporal trends (year + month)
✔ Multi-entity tagging
✔ Editable keyword rules (no code changes needed)
✔ Filterable tagged article table

---

# 🔮 Natural Next Upgrades (Highly Recommended)

Given your trajectory, the **next logical steps** are:

1. 🔁 **Persist tags to JSON / DuckDB**
2. 🧠 Replace rule-based tags with:

   * spaCy NER
   * FinBERT / ESG classifiers
3. 🕸 Build **Entity → Source → Time knowledge graph**
4. 📊 Add **event clustering per entity**
5. 🔔 Alert when entity frequency spikes (early-warning system)

If you want, next I can:

* Convert this into **DuckDB-backed analytics**
* Add **NER-powered auto-tagging**
* Build **interactive entity timelines**
* Generate **ESG risk dashboards per entity**

Just tell me what you want to build next.

Good catch — this error is **100% deterministic** and easy to fix once you see it 👍
You did nothing wrong conceptually; this is a **pandas column-renaming trap**.

---

## 🔥 Root Cause (Why this happens)

This line is the problem:

```python
source_counts = (
    df["source"]
    .value_counts()
    .reset_index()
    .rename(columns={"index": "source", "source": "count"})
)
```

### What actually happens in pandas:

Depending on pandas version, `value_counts().reset_index()` produces **one of these**:

#### Case A (newer pandas)

```text
index | source
```

#### Case B (older / mixed behavior)

```text
source | count
```

So when you later do:

```python
source_counts.set_index("source")
```

👉 sometimes **`source` does not exist**, hence:

```
KeyError: "None of ['source'] are in the columns"
```

---

## ✅ Correct, Version-SAFE Fix

**Never rely on implicit column names.
Always rename explicitly after reset_index().**

---

# ✅ FIXED `01_Source_Distribution.py` (COMPLETE, SAFE VERSION)

Replace your file **entirely** with this version.

```python
import streamlit as st
import pandas as pd
from pathlib import Path
from urllib.parse import urlparse

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="📊 Source & Time Distribution",
    layout="wide"
)

st.title("📊 Source, Time & Entity Distribution")
st.caption("News source analysis, temporal trends, and entity tagging")

# --------------------------------------------------
# Load Data
# --------------------------------------------------
DATA_FILE = Path("data/news.csv")

if not DATA_FILE.exists():
    st.error("❌ data/news.csv not found")
    st.stop()

df = pd.read_csv(DATA_FILE)

# --------------------------------------------------
# Date Normalization (SAFE)
# --------------------------------------------------
df["isoDate_parsed"] = (
    pd.to_datetime(df["isoDate"], errors="coerce", utc=True)
      .dt.tz_localize(None)
)

df = df.dropna(subset=["isoDate_parsed"])

df["year"] = df["isoDate_parsed"].dt.year
df["month"] = df["isoDate_parsed"].dt.to_period("M").astype(str)

# --------------------------------------------------
# Source Extraction (ROBUST)
# --------------------------------------------------
def extract_domain(url):
    try:
        return urlparse(str(url)).netloc.replace("www.", "")
    except Exception:
        return "unknown"

df["source"] = df["link"].apply(extract_domain)

# --------------------------------------------------
# Entity Dictionary
# --------------------------------------------------
st.sidebar.header("🏷 Entity Tag Configuration")

default_entities = {
    "BMTR": ["bmtr", "global mediacom"],
    "MNC": ["mnc"],
    "MNCN": ["mncn", "media nusantara citra"],
    "PNLF": ["pnlf", "panin financial"]
}

entity_dict = {}

for entity, keywords in default_entities.items():
    kw = st.sidebar.text_input(
        f"{entity} keywords",
        value=", ".join(keywords)
    )
    entity_dict[entity] = [k.strip().lower() for k in kw.split(",") if k.strip()]

# --------------------------------------------------
# Entity Tagging
# --------------------------------------------------
def tag_entities(row):
    text = " ".join(
        [
            str(row.get("title", "")),
            str(row.get("contentSnippet", "")),
            str(row.get("ContentHTML", ""))
        ]
    ).lower()

    tags = []
    for entity, keywords in entity_dict.items():
        if any(k in text for k in keywords):
            tags.append(entity)
    return tags

df["entity_tags"] = df.apply(tag_entities, axis=1)
df["entity_tags_str"] = df["entity_tags"].apply(lambda x: ", ".join(x))

# --------------------------------------------------
# Tabs
# --------------------------------------------------
tab1, tab2, tab3 = st.tabs(
    ["🌐 Source Distribution", "📆 Time Distribution", "🏷 Entity-Tagged Articles"]
)

# --------------------------------------------------
# 🌐 Source Distribution (FIXED)
# --------------------------------------------------
with tab1:
    st.subheader("🌐 News Source Distribution")

    source_counts = (
        df.groupby("source")
          .size()
          .reset_index(name="count")
          .sort_values("count", ascending=False)
    )

    col1, col2 = st.columns([2, 1])

    with col1:
        st.bar_chart(
            source_counts.set_index("source")["count"]
        )

    with col2:
        st.dataframe(
            source_counts,
            use_container_width=True
        )

# --------------------------------------------------
# 📆 Time Distribution
# --------------------------------------------------
with tab2:
    st.subheader("📆 News Distribution Over Time")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📅 Articles per Year")
        yearly = df.groupby("year").size()
        st.bar_chart(yearly)

    with col2:
        st.markdown("### 📅 Articles per Month")
        monthly = df.groupby("month").size()
        st.line_chart(monthly)

# --------------------------------------------------
# 🏷 Entity-Tagged Articles
# --------------------------------------------------
with tab3:
    st.subheader("🏷 Entity-Tagged News")

    selected_entities = st.multiselect(
        "Filter by entity",
        options=sorted(entity_dict.keys())
    )

    filtered = df.copy()

    if selected_entities:
        filtered = filtered[
            filtered["entity_tags"].apply(
                lambda tags: any(e in tags for e in selected_entities)
            )
        ]

    st.dataframe(
        filtered[
            [
                "title",
                "publicationDate",
                "source",
                "entity_tags_str",
                "link"
            ]
        ],
        use_container_width=True
    )

    st.caption("Articles may belong to multiple entities")
```

---

## 🧠 Why This Fix Is the RIGHT One

| Old approach                   | New approach                                 |
| ------------------------------ | -------------------------------------------- |
| `value_counts().reset_index()` | `groupby().size().reset_index(name="count")` |
| Implicit column names          | Explicit, guaranteed columns                 |
| Version fragile                | Version-safe                                 |
| Hard to debug                  | Transparent                                  |

---

## ✅ You’re Now Stable

This page will now:

* ✅ Never crash on `source` column
* ✅ Work across pandas versions
* ✅ Scale to large datasets
* ✅ Be safe to extend (DuckDB, charts, KG)

---

## 🚀 What I Recommend Next (Natural Progression)

1. 📊 **Entity × Source heatmap**
2. 🧠 **NER-assisted tagging (spaCy / FinBERT)**
3. 🕸 **Entity → Source → Time knowledge graph**
4. 🔔 **Spike detection per entity (event alerts)**

Say **“Add heatmap”**, **“Add NER”**, or **“Persist tags to DB”** and I’ll extend this cleanly without breaking your app.
# esg_news

That’s an **excellent architectural decision** 👍
What you’re describing is essentially a **control / filter workspace** that drives tagging, analytics, and views across pages — very clean and scalable.

Below is a **proper Streamlit design** using **`st.session_state` as a single source of truth**, with **dedicated pages**:

---

# 🧠 Architecture Overview (What We’ll Build)

### Pages

1. **🎛 Filter & Tag Control Panel**

   * Define filters (date, source, keywords)
   * Define entity tags (BMTR, MNC, MNCN, etc.)
   * Choose tagging strategy (title-only)
   * Persist everything in `session_state`

2. **📊 Analytics Pages**

   * Source distribution
   * Time distribution
   * Entity-tagged table
     👉 These pages *consume* the filters + tags automatically

---

# 📁 Recommended Project Structure

```
esg_news/
│
├── app.py                     # initializes session state
├── data/
│   └── news.csv
│
├── pages/
│   ├── 00_Filter_&_Tag_Control.py
│   ├── 01_Source_Distribution.py
│   ├── 02_Entity_Tagged_Table.py
```

---

# 🧩 Core Idea (Very Important)

> **Filters & tags live in `st.session_state`**
> All other pages **read from it**
> No duplication, no inconsistency

---

# 🟢 `app.py` (Session Initialization)

```python

```

---

# 🎛 `pages/00_Filter_&_Tag_Control.py`

This is your **control center**.

```python


```

---

# 📊 Shared Utility (Used by All Pages)

You’ll reuse this logic across pages.

```python

```

(You can place this in `utils/filters.py` later.)

---

# 🏷 Entity Tagging (Shared Logic)

```python
def tag_entities_title_only(df):
    entity_dict = st.session_state.entity_dict

    def tag(title):
        title = str(title).lower()
        return [
            entity
            for entity, kws in entity_dict.items()
            if any(k in title for k in kws)
        ]

    df["entity_tags"] = df["title"].apply(tag)
    df["entity_tags_str"] = df["entity_tags"].apply(lambda x: ", ".join(x))
    return df
```

---

# 🧾 `pages/03_Entity_Tagged_Table.py`

```python

```

---

# ✅ What You Gain With This Design

✔ Clean separation of concerns
✔ Filters applied consistently across pages
✔ Entity tagging controlled centrally
✔ No duplicated logic
✔ Easy to add:

* Save filters
* Presets
* User profiles
* Alerts

---

# 🚀 Natural Next Steps (Highly Recommended)

1. 💾 Persist filters + tags to JSON / DuckDB
2. 📊 Entity × Time heatmaps
3. 🕸 Entity-centric knowledge graph
4. 🔔 Spike detection per entity
5. 🧠 Upgrade tagging to NER (optional later)

If you want, next I can:

* Refactor into a `utils/` module cleanly
* Add **filter presets**
* Add **interactive tagging UI (manual override)**

Just tell me which one you want next.
```

## 📁 `app.py`

```python
import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="📰 News Data Explorer",
    layout="wide"
)

st.title("📰 News / RSS Data Explorer")
st.caption("Safe timezone-aware filtering for news datasets")

# --------------------------------------------------
# Load Data
# --------------------------------------------------
DATA_DIR = Path("data")

uploaded_file = st.file_uploader(
    "Upload CSV or JSON file",
    type=["csv", "json"]
)

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_json(uploaded_file)
else:
    default_file = DATA_DIR / "news.csv"
    if not default_file.exists():
        st.warning("Upload a file or place `data/news.csv` in the project.")
        st.stop()
    df = pd.read_csv(default_file)

# --------------------------------------------------
# Date Normalization (CRITICAL FIX)
# --------------------------------------------------
# Parse ISO dates as UTC, then REMOVE timezone
df["isoDate_parsed"] = (
    pd.to_datetime(df["isoDate"], errors="coerce", utc=True)
      .dt.tz_localize(None)
)

# Drop rows with invalid dates (optional but safer)
df = df.dropna(subset=["isoDate_parsed"])

# --------------------------------------------------
# Sidebar Filters
# --------------------------------------------------
st.sidebar.header("🔎 Filters")

search_text = st.sidebar.text_input("Search title or snippet")

date_min = df["isoDate_parsed"].min().date()
date_max = df["isoDate_parsed"].max().date()

date_range = st.sidebar.date_input(
    "Publication date range",
    value=(date_min, date_max),
    min_value=date_min,
    max_value=date_max
)

# --------------------------------------------------
# Apply Filters (SAFE)
# --------------------------------------------------
filtered_df = df.copy()

# Text search
if search_text:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(search_text, case=False, na=False) |
        filtered_df["contentSnippet"].str.contains(search_text, case=False, na=False)
    ]

# Date filter
if len(date_range) == 2:
    start_date, end_date = date_range

    start_ts = pd.Timestamp(start_date)
    end_ts = pd.Timestamp(end_date) + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)

    filtered_df = filtered_df[
        (filtered_df["isoDate_parsed"] >= start_ts) &
        (filtered_df["isoDate_parsed"] <= end_ts)
    ]

# --------------------------------------------------
# Summary Metrics
# --------------------------------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Articles", len(df))
col2.metric("Filtered Articles", len(filtered_df))
col3.metric(
    "Date Range",
    f"{date_min} → {date_max}"
)

st.divider()

st.set_page_config(page_title="📰 ESG News Intelligence", layout="wide")

# --------------------------------------------------
# Session State Initialization
# --------------------------------------------------
if "filters" not in st.session_state:
    st.session_state.filters = {
        "date_range": None,
        "sources": [],
        "keyword": ""
    }

if "entity_dict" not in st.session_state:
    st.session_state.entity_dict = {
        "BMTR": ["bmtr", "global mediacom"],
        "MNC": ["mnc"],
        "MNCN": ["mncn", "media nusantara citra"],
        "PNLF": ["pnlf", "panin financial"]
    }

st.title("📰 ESG News Intelligence Dashboard")
st.caption("Use the Filter & Tag Control page to configure analysis")

# --------------------------------------------------
# Article Viewer
# --------------------------------------------------
st.subheader("🗂 Articles")

for _, row in filtered_df.iterrows():
    with st.expander(row["title"], expanded=False):

        st.markdown(f"🔗 **Source:** [Open article]({row['link']})")

        if pd.notna(row.get("original_links")):
            st.markdown(f"🌐 **Original link:** [View]({row['original_links']})")

        st.markdown(f"🗓 **Published:** `{row['publicationDate']}`")
        st.markdown(f"🆔 **GUID:** `{row.get('guid_global_unique_id_identifier', 'N/A')}`")

        if pd.notna(row.get("contentSnippet")):
            st.markdown("### 📝 Snippet")
            st.write(row["contentSnippet"])

        if pd.notna(row.get("ContentHTML")):
            st.markdown("### 🧾 Full Content")
            st.components.v1.html(
                row["ContentHTML"],
                height=300,
                scrolling=True
            )

# --------------------------------------------------
# Raw Table
# --------------------------------------------------
with st.expander("📦 Raw Data Table"):
    st.dataframe(
        filtered_df[
            [
                "title",
                "publicationDate",
                "isoDate",
                "link",
                "original_links"
            ]
        ],
        use_container_width=True
    )


# import streamlit as st
# import pandas as pd
# from dateutil import parser
# from pathlib import Path

# # -----------------------------
# # Page Config
# # -----------------------------
# st.set_page_config(
#     page_title="📰 News Data Explorer",
#     layout="wide"
# )

# st.title("📰 News / RSS Data Explorer")
# st.caption("Visualize, filter, and inspect news data sources")

# # -----------------------------
# # Load Data
# # -----------------------------
# DATA_DIR = Path("data")

# uploaded_file = st.file_uploader(
#     "Upload CSV or JSON file",
#     type=["csv", "json"]
# )

# if uploaded_file:
#     if uploaded_file.name.endswith(".csv"):
#         df = pd.read_csv(uploaded_file)
#     else:
#         df = pd.read_json(uploaded_file)
# else:
#     default_file = DATA_DIR / "news.csv"
#     if not default_file.exists():
#         st.warning("Upload a file or place `data/news.csv` in the project.")
#         st.stop()
#     df = pd.read_csv(default_file)

# # -----------------------------
# # Normalize Dates
# # -----------------------------
# def safe_parse_date(x):
#     try:
#         return parser.parse(str(x))
#     except Exception:
#         return None

# df["isoDate_parsed"] = df["isoDate"].apply(safe_parse_date)

# # -----------------------------
# # Sidebar Filters
# # -----------------------------
# st.sidebar.header("🔎 Filters")

# search_text = st.sidebar.text_input("Search title or snippet")

# date_min = df["isoDate_parsed"].min()
# date_max = df["isoDate_parsed"].max()

# date_range = st.sidebar.date_input(
#     "Publication date range",
#     value=(date_min.date(), date_max.date())
# )

# # -----------------------------
# # Apply Filters
# # -----------------------------
# filtered_df = df.copy()

# if search_text:
#     filtered_df = filtered_df[
#         filtered_df["title"].str.contains(search_text, case=False, na=False) |
#         filtered_df["contentSnippet"].str.contains(search_text, case=False, na=False)
#     ]

# if len(date_range) == 2:
#     start, end = date_range
#     filtered_df = filtered_df[
#         (filtered_df["isoDate_parsed"] >= pd.to_datetime(start)) &
#         (filtered_df["isoDate_parsed"] <= pd.to_datetime(end))
#     ]

# # -----------------------------
# # Summary Metrics
# # -----------------------------
# col1, col2, col3 = st.columns(3)

# col1.metric("Total Articles", len(df))
# col2.metric("Filtered Articles", len(filtered_df))
# col3.metric("Date Range", f"{date_min.date()} → {date_max.date()}")

# st.divider()

# # -----------------------------
# # Article List View
# # -----------------------------
# st.subheader("🗂 Articles")

# for idx, row in filtered_df.iterrows():
#     with st.expander(row["title"], expanded=False):

#         st.markdown(
#             f"🔗 **Source Link:** [Open Article]({row['link']})"
#         )

#         if pd.notna(row.get("original_links")):
#             st.markdown(
#                 f"🌐 **Original Link:** [View]({row['original_links']})"
#             )

#         st.markdown(
#             f"🗓 **Published:** `{row.get('publicationDate', 'N/A')}`"
#         )

#         st.markdown(
#             f"🆔 **GUID:** `{row.get('guid_global_unique_id_identifier', 'N/A')}`"
#         )

#         if pd.notna(row.get("contentSnippet")):
#             st.markdown("### 📝 Snippet")
#             st.write(row["contentSnippet"])

#         if pd.notna(row.get("ContentHTML")):
#             st.markdown("### 🧾 Full Content")
#             st.components.v1.html(
#                 row["ContentHTML"],
#                 height=300,
#                 scrolling=True
#             )

# # -----------------------------
# # Raw Data View
# # -----------------------------
# with st.expander("📦 Raw Data Table"):
#     st.dataframe(
#         filtered_df[
#             [
#                 "title",
#                 "publicationDate",
#                 "isoDate",
#                 "link",
#                 "original_links"
#             ]
#         ],
#         use_container_width=True
#     )
```

## 📁 `cleaners.py`

```python
import logging
import time
import pandas as pd
from pathlib import Path
from tqdm import tqdm
from newspaper import Article

# --------------------------------------------------
# CONFIG
# --------------------------------------------------
DATA_PATH = Path("data/news.csv")
OUT_PATH = Path("data/news_enriched.csv")
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# LOGGING
# --------------------------------------------------
logging.basicConfig(
    filename=LOG_DIR / "scraper.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logging.info("🚀 Scraper started")

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
df = pd.read_csv(DATA_PATH)

if "original_links" not in df.columns:
    raise ValueError("original_links column not found")

# --------------------------------------------------
# SCRAPE FUNCTION
# --------------------------------------------------
def scrape_article(url):
    try:
        article = Article(url)
        article.download()
        article.parse()

        return {
            "text": article.text,
            "authors": ", ".join(article.authors),
            "top_image": article.top_image,
            "publish_date": article.publish_date,
            "status": "ok",
        }

    except Exception as e:
        logging.error(f"❌ Failed: {url} | {e}")
        return {
            "text": "",
            "authors": "",
            "top_image": "",
            "publish_date": None,
            "status": "failed",
        }

# --------------------------------------------------
# SCRAPING LOOP
# --------------------------------------------------
results = []

for _, row in tqdm(df.iterrows(), total=len(df)):
    url = row["original_links"]

    if not isinstance(url, str) or not url.startswith("http"):
        logging.warning(f"⚠ Invalid URL: {url}")
        results.append({})
        continue

    result = scrape_article(url)
    results.append(result)

    time.sleep(1)  # politeness delay

# --------------------------------------------------
# MERGE & SAVE
# --------------------------------------------------
result_df = pd.DataFrame(results)
df = pd.concat([df.reset_index(drop=True), result_df], axis=1)

df.to_csv(OUT_PATH, index=False)
logging.info(f"✅ Scraping finished | saved to {OUT_PATH}")
```

## 📁 `entity_analysis.py`

```python
import pandas as pd
from collections import Counter
import json

DATA = "data/news_enriched.csv"
OUT = "data/entity_distribution.json"

df = pd.read_csv(DATA)

counter = Counter()

for tags in df["entity_tags"].dropna():
    for t in tags.split(","):
        counter[t.strip()] += 1

with open(OUT, "w") as f:
    json.dump(counter, f, indent=2)

print("✅ Entity distribution saved")
```

## 📁 `pages/00_Source_Distribution.py`

```python
import streamlit as st
import pandas as pd
from pathlib import Path
from urllib.parse import urlparse

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="📊 Source & Time Distribution",
    layout="wide"
)

st.title("📊 Source, Time & Entity Distribution")
st.caption("News source analysis, temporal trends, and entity tagging")

# --------------------------------------------------
# Load Data
# --------------------------------------------------
DATA_FILE = Path("data/news.csv")

if not DATA_FILE.exists():
    st.error("❌ data/news.csv not found")
    st.stop()

df = pd.read_csv(DATA_FILE)

# --------------------------------------------------
# Date Normalization (SAFE)
# --------------------------------------------------
df["isoDate_parsed"] = (
    pd.to_datetime(df["isoDate"], errors="coerce", utc=True)
      .dt.tz_localize(None)
)

df = df.dropna(subset=["isoDate_parsed"])

df["year"] = df["isoDate_parsed"].dt.year
df["month"] = df["isoDate_parsed"].dt.to_period("M").astype(str)

# --------------------------------------------------
# Source Extraction (ROBUST)
# --------------------------------------------------
def extract_domain(url):
    try:
        return urlparse(str(url)).netloc.replace("www.", "")
    except Exception:
        return "unknown"

df["source"] = df["original_links"].apply(extract_domain)

# --------------------------------------------------
# Entity Dictionary
# --------------------------------------------------
st.sidebar.header("🏷 Entity Tag Configuration")

default_entities = {
    "BMTR": ["bmtr", "global mediacom"],
    "MIKA": ["mitra keluarga", "mika", "Mitra Keluarga Karyasehat"],
    "MAPA": ["mapa", "mitra adiperkasa", "MAP"],
    "TKIM": ["tkim","tjiwi kimia"],
    "GJTL": ["gjtl", "gajah tunggal"],
    "INKP": ["inkp", "indah kiat"],
    "MPMX": ["mpmx", "mitra pinasthika"],
    "BFIN": ["bfin", "bfi", "bfi finance"],
    "INDF": ["indf", "indofood"],
    "CPIN": ["cpin", "charoen"],
    "TBIG": ["tbig", "tower bersama"],
    "MNCN": ["mncn", "media nusantara citra", "mnc"],
    "PNLF": ["pnlf", "panin", "panin financial", "pnbn"],
    "HRUM": ["hrum", "harum energy", "Harum Nickel"],
    "UNVR": ["unvr", "unilever"],
    "NCKL": ["Harita Nickel", "NCKL"],
    "JPFA": ["jpfa", "japfa"],
    "EXCL": ["excl", "XL", "Axiata"],
    "EMTK": ["Emtek","emtk"],
    "SCMA": ["SCMA", "Surya Citra Media"],
    "EXCL": ["excl", "XL", "Axiata"],
    "CTRA": ["ctra", "Ciputra"],
    "PWON": ["pwon", "pakuwon"],
    "BUKA": ["buka", "bukalapak"],
    "MBMA": ["mbma", "merdeka battery"],
    "ESSA": ["essa"],
    "SMGR": ["smgr", "semen indonesia", "sig"],
    "INTP": ["intp", "Indocement"],
    "BTPS": ["btps", "btpn"],
    "SRTG": ["srtg", "saratoga"],
    "MIKA": ["mika"],
    "UNTR": ["untr","united tractor"],
    "INDY": ["indy","indika"],
    "ITMG": ["itmg"],
    "MYOR": ["myor", "mayora"],
    "TOWR": ["towr", "Sarana Menara"],
    "ACES": ["aces", "ace hardware", "aspirasi hidup", "azko"],
    "ERAA": ["eraa", "erajaya"],
    "ISAT": ["isat", "Indosat"],
    "PANI": ["pani", "PIK", "pantai indah kapuk dua"],
    "AVIA": ["avia", "avian"],
    "BMRI": ["bmri", "bank mandiri"],
    "BSDE": ["bsde", "bumi serpong damai"],
    "NISP": ["nisp", "ocbc indonesia", "ocbc"],
    "GOTO": ["goto", "gojek", "tokopedia"],
    "BRPT": ["brpt", "Barito Pacific"],
    "KLBF": ["klbf", "Kimia Farma", "Kalbe Farma", "Kalbe"],
    "BRMS": ["brms", "Bumi Resources"],
    "PGAS": ["pgas", "Perusahaan Gas Negara"],
    "HEAL": ["heal", "Hermina"],
    "Sinarmas": ["sinarmas", "Sinar Mas"],
    "BBNI":["bbni", "bni"],
    "AMRT": ["amrt", "alfamart"],
    "HMSP": ["hmsp", "Sampoerna"],
    "AKRA": ["akra", "AKR", "AKR Corporindo"],
    "ASII": ["asii", "astra"],

}

entity_dict = {}

for entity, keywords in default_entities.items():
    kw = st.sidebar.text_input(
        f"{entity} keywords",
        value=", ".join(keywords)
    )
    entity_dict[entity] = [k.strip().lower() for k in kw.split(",") if k.strip()]

def tag_entities(row):
    title_text = str(row.get("title", "")).lower()

    tags = []
    for entity, keywords in entity_dict.items():
        if any(k in title_text for k in keywords):
            tags.append(entity)
    return tags

df["entity_tags"] = df.apply(tag_entities, axis=1)
df["entity_tags_str"] = df["entity_tags"].apply(lambda x: ", ".join(x))

# --------------------------------------------------
# Tabs
# --------------------------------------------------
tab1, tab2, tab3 = st.tabs(
    ["🌐 Source Distribution", "📆 Time Distribution", "🏷 Entity-Tagged Articles"]
)

# --------------------------------------------------
# 🌐 Source Distribution (FIXED)
# --------------------------------------------------
with tab1:
    st.subheader("🌐 News Source Distribution")

    source_counts = (
        df.groupby("source")
          .size()
          .reset_index(name="count")
          .sort_values("count", ascending=False)
    )

    col1, col2 = st.columns([2, 1])

    with col1:
        st.bar_chart(
            source_counts.set_index("source")["count"]
        )

    with col2:
        st.dataframe(
            source_counts,
            use_container_width=True
        )

# --------------------------------------------------
# 📆 Time Distribution
# --------------------------------------------------
with tab2:
    st.subheader("📆 News Distribution Over Time")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📅 Articles per Year")
        yearly = df.groupby("year").size()
        st.bar_chart(yearly)

    with col2:
        st.markdown("### 📅 Articles per Month")
        monthly = df.groupby("month").size()
        st.line_chart(monthly)

# --------------------------------------------------
# 🏷 Entity-Tagged Articles
# --------------------------------------------------
with tab3:
    st.subheader("🏷 Entity-Tagged News")

    selected_entities = st.multiselect(
        "Filter by entity",
        options=sorted(entity_dict.keys())
    )

    filtered = df.copy()

    if selected_entities:
        filtered = filtered[
            filtered["entity_tags"].apply(
                lambda tags: any(e in tags for e in selected_entities)
            )
        ]

    st.dataframe(
        filtered[
            [
                "title",
                "publicationDate",
                "source",
                "entity_tags_str",
                "link",
                "original_links"
            ]
        ],
        use_container_width=True
    )

    st.caption("Articles may belong to multiple entities")



# --------------------------------------------------
# Entity Tagging
# --------------------------------------------------
# def tag_entities(row):
#     text = " ".join(
#         [
#             str(row.get("title", "")),
#             str(row.get("contentSnippet", "")),
#             str(row.get("ContentHTML", ""))
#         ]
#     ).lower()

#     tags = []
#     for entity, keywords in entity_dict.items():
#         if any(k in text for k in keywords):
#             tags.append(entity)
#     return tags

# import streamlit as st
# import pandas as pd
# from pathlib import Path
# from urllib.parse import urlparse

# # --------------------------------------------------
# # Page Config
# # --------------------------------------------------
# st.set_page_config(
#     page_title="📊 Source & Time Distribution",
#     layout="wide"
# )

# st.title("📊 Source, Time & Entity Distribution")
# st.caption("News source analysis, temporal trends, and entity tagging")

# # --------------------------------------------------
# # Load Data
# # --------------------------------------------------
# DATA_DIR = Path("data")
# DATA_FILE = DATA_DIR / "news.csv"

# if not DATA_FILE.exists():
#     st.error("❌ data/news.csv not found")
#     st.stop()

# df = pd.read_csv(DATA_FILE)

# # --------------------------------------------------
# # Date Normalization (SAFE)
# # --------------------------------------------------
# df["isoDate_parsed"] = (
#     pd.to_datetime(df["isoDate"], errors="coerce", utc=True)
#       .dt.tz_localize(None)
# )

# df = df.dropna(subset=["isoDate_parsed"])

# df["year"] = df["isoDate_parsed"].dt.year
# df["month"] = df["isoDate_parsed"].dt.to_period("M").astype(str)

# # --------------------------------------------------
# # Source Extraction
# # --------------------------------------------------
# def extract_domain(url):
#     try:
#         return urlparse(url).netloc.replace("www.", "")
#     except Exception:
#         return "unknown"

# df["source"] = df["link"].apply(extract_domain)

# # --------------------------------------------------
# # Entity Dictionary (EDITABLE)
# # --------------------------------------------------
# st.sidebar.header("🏷 Entity Tag Configuration")

# default_entities = {
#     "BMTR": ["bmtr", "global mediacom"],
#     "MNC": ["mnc"],
#     "MNCN": ["mncn", "media nusantara citra"],
#     "PNLF": ["pnlf", "panin financial"]
# }

# entity_dict = {}

# for entity, keywords in default_entities.items():
#     kw = st.sidebar.text_input(
#         f"{entity} keywords (comma-separated)",
#         value=", ".join(keywords)
#     )
#     entity_dict[entity] = [k.strip().lower() for k in kw.split(",") if k.strip()]

# # --------------------------------------------------
# # Entity Tagging Logic
# # --------------------------------------------------
# def tag_entities(row, entity_dict):
#     text = " ".join(
#         [
#             str(row.get("title", "")),
#             str(row.get("contentSnippet", "")),
#             str(row.get("ContentHTML", ""))
#         ]
#     ).lower()

#     tags = []
#     for entity, keywords in entity_dict.items():
#         if any(k in text for k in keywords):
#             tags.append(entity)

#     return tags

# df["entity_tags"] = df.apply(tag_entities, axis=1, entity_dict=entity_dict)
# df["entity_tags_str"] = df["entity_tags"].apply(lambda x: ", ".join(x) if x else "")

# # --------------------------------------------------
# # Layout
# # --------------------------------------------------
# tab1, tab2, tab3 = st.tabs(
#     ["🌐 Source Distribution", "📆 Time Distribution", "🏷 Entity-Tagged Articles"]
# )

# # --------------------------------------------------
# # 🌐 Source Distribution
# # --------------------------------------------------
# with tab1:
#     st.subheader("🌐 News Source Distribution")

#     source_counts = (
#         df["source"]
#         .value_counts()
#         .reset_index()
#         .rename(columns={"index": "source", "source": "count"})
#     )

#     col1, col2 = st.columns([2, 1])

#     with col1:
#         st.bar_chart(
#             source_counts.set_index("source")["count"]
#         )

#     with col2:
#         st.dataframe(
#             source_counts,
#             use_container_width=True
#         )

# # --------------------------------------------------
# # 📆 Time Distribution
# # --------------------------------------------------
# with tab2:
#     st.subheader("📆 News Distribution Over Time")

#     col1, col2 = st.columns(2)

#     with col1:
#         st.markdown("### 📅 Articles per Year")
#         yearly = df.groupby("year").size()
#         st.bar_chart(yearly)

#     with col2:
#         st.markdown("### 📅 Articles per Month")
#         monthly = df.groupby("month").size()
#         st.line_chart(monthly)

# # --------------------------------------------------
# # 🏷 Entity-Tagged Articles
# # --------------------------------------------------
# with tab3:
#     st.subheader("🏷 Entity-Tagged News")

#     selected_entities = st.multiselect(
#         "Filter by entity tag",
#         options=sorted(entity_dict.keys())
#     )

#     tagged_df = df.copy()

#     if selected_entities:
#         tagged_df = tagged_df[
#             tagged_df["entity_tags"].apply(
#                 lambda tags: any(e in tags for e in selected_entities)
#             )
#         ]

#     st.dataframe(
#         tagged_df[
#             [
#                 "title",
#                 "publicationDate",
#                 "source",
#                 "entity_tags_str",
#                 "link"
#             ]
#         ],
#         use_container_width=True
#     )

#     st.caption("Each article can belong to multiple entities")
```

## 📁 `pages/01_Filter_&_Tag_Control.py`

```python
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="🎛 Filter & Tag Control", layout="wide")
st.title("🎛 Filter & Tag Control Panel")

DATA_FILE = Path("data/news.csv")
df = pd.read_csv(DATA_FILE)


# --------------------------------------------------
# Date Filter
# --------------------------------------------------
st.subheader("📅 Date Filter")

df["isoDate_parsed"] = (
    pd.to_datetime(df["isoDate"], errors="coerce", utc=True)
      .dt.tz_localize(None)
)

min_date = df["isoDate_parsed"].min().date()
max_date = df["isoDate_parsed"].max().date()

date_range = st.date_input(
    "Select date range",
    value=(min_date, max_date)
)

st.session_state.filters["date_range"] = date_range

# --------------------------------------------------
# Source Filter
# --------------------------------------------------
st.subheader("🌐 Source Filter")

df["source"] = df["link"].str.extract(r"https?://([^/]+)/")[0]

sources = sorted(df["source"].dropna().unique().tolist())

selected_sources = st.multiselect(
    "Select sources",
    options=sources,
    default=st.session_state.filters.get("sources", [])
)

st.session_state.filters["sources"] = selected_sources

# --------------------------------------------------
# Keyword Filter
# --------------------------------------------------
st.subheader("🔎 Keyword Filter")

keyword = st.text_input(
    "Filter by keyword in title",
    value=st.session_state.filters.get("keyword", "")
)

st.session_state.filters["keyword"] = keyword

# --------------------------------------------------
# Entity Tag Configuration
# --------------------------------------------------
st.subheader("🏷 Entity Tagging (Title-Based)")

entity_dict = {}

for entity, keywords in st.session_state.entity_dict.items():
    new_kw = st.text_input(
        f"{entity} keywords",
        value=", ".join(keywords)
    )
    entity_dict[entity] = [k.strip().lower() for k in new_kw.split(",") if k.strip()]

st.session_state.entity_dict = entity_dict

st.success("✅ Filters and tags updated — navigate to analytics pages")
```

## 📁 `pages/03_Entity_Tagged_Table.py`

```python
import streamlit as st
import pandas as pd
from pathlib import Path
from utils import apply_filters, tag_entities_title_only

st.set_page_config(page_title="🏷 Entity-Tagged Articles", layout="wide")
st.title("🏷 Entity-Tagged Articles")

df = pd.read_csv(Path("data/news.csv"))

df["isoDate_parsed"] = (
    pd.to_datetime(df["isoDate"], errors="coerce", utc=True)
      .dt.tz_localize(None)
)

df["source"] = df["link"].str.extract(r"https?://([^/]+)/")[0]

df = apply_filters(df)
df = tag_entities_title_only(df)

st.dataframe(
    df[
        ["title", "publicationDate", "source", "entity_tags_str", "link"]
    ],
    use_container_width=True
)
```

## 📁 `pages/04_news.py`

```python
import streamlit as st
import pandas as pd
from pathlib import Path
from newspaper import Article
from urllib.parse import urlparse
import time
import logging
from collections import Counter
from datetime import datetime

# ==================================================
# PAGE CONFIG
# ==================================================
st.set_page_config(page_title="📰 News Scraper (Resume Safe)", layout="wide")
st.title("📰 News Scraper & Entity Analytics — Resume Safe")

# ==================================================
# PATHS
# ==================================================
DATA_DIR = Path("data")
LOG_DIR = Path("logs")
DATA_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

INPUT_FILE = DATA_DIR / "news.csv"
OUTPUT_FILE = DATA_DIR / "news_enriched.csv"
LOG_FILE = LOG_DIR / "scraper.log"

# ==================================================
# LOGGING
# ==================================================
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

# ==================================================
# LOAD DATA (RESUME MODE)
# ==================================================
if OUTPUT_FILE.exists():
    df = pd.read_csv(OUTPUT_FILE)
    st.success("📄 Loaded checkpoint: news_enriched.csv (resume mode)")
elif INPUT_FILE.exists():
    df = pd.read_csv(INPUT_FILE)
    st.info("📄 Loaded fresh input: news.csv")
else:
    st.error("❌ data/news.csv not found")
    st.stop()

if "original_links" not in df.columns:
    st.error("❌ 'original_links' column missing")
    st.stop()

# ==================================================
# SAFE COLUMN NORMALIZATION
# ==================================================
EXPECTED_COLUMNS = {
    "source": "",
    "scrape_status": "not_scraped",
    "authors": "",
    "publish_date": None,
    "full_text": "",
    "retry_count": 0,
}

for col, default in EXPECTED_COLUMNS.items():
    if col not in df.columns:
        df[col] = default

# ==================================================
# SOURCE EXTRACTION
# ==================================================
def extract_domain(url):
    try:
        return urlparse(str(url)).netloc.replace("www.", "")
    except Exception:
        return "unknown"

df["source"] = df["original_links"].apply(extract_domain)

# ==================================================
# SIDEBAR CONTROLS
# ==================================================
st.sidebar.header("⚙ Scraper Controls")

delay = st.sidebar.slider("Request delay (sec)", 0.25, 5.0, 1.0, 0.5)

batch_size = st.sidebar.number_input(
    "Batch size (rows per save)",
    min_value=10,
    max_value=500,
    value=100,
    step=10,
)

max_retries = st.sidebar.number_input(
    "Max retries per URL",
    min_value=1,
    max_value=10,
    value=3,
)

run_scraper = st.sidebar.button("🚀 Run / Resume Scraper")

# ==================================================
# SCRAPER
# ==================================================
def scrape_article(url):
    try:
        article = Article(
            url,
            language="en",
            request_timeout=15,
            browser_user_agent=(
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
            ),
        )
        article.download()
        article.parse()

        return {
            "full_text": article.text,
            "authors": ", ".join(article.authors),
            "publish_date": article.publish_date,
            "scrape_status": "ok",
        }
    except Exception as e:
        logging.error(f"❌ Failed: {url} | {e}")
        return None

# ==================================================
# RUN SCRAPER (FULL RESUME SAFE)
# ==================================================
if run_scraper:
    st.info("⏳ Scraping started (resume-safe mode)…")

    work_df = df[
        (df["scrape_status"] != "ok") &
        (df["retry_count"] < max_retries)
    ]

    total_remaining = len(work_df)

    if total_remaining == 0:
        st.success("✅ Nothing left to scrape.")
    else:
        progress = st.progress(0)
        status = st.empty()

        processed = 0
        batch_counter = 0
        last_save_time = time.time()

        for idx in work_df.index:
            url = df.at[idx, "original_links"]

            if not isinstance(url, str) or not url.startswith("http"):
                df.at[idx, "scrape_status"] = "invalid_url"
                continue

            result = scrape_article(url)

            if result:
                for k, v in result.items():
                    df.at[idx, k] = v
            else:
                df.at[idx, "retry_count"] += 1
                if df.at[idx, "retry_count"] >= max_retries:
                    df.at[idx, "scrape_status"] = "dead"
                else:
                    df.at[idx, "scrape_status"] = "failed"

            processed += 1
            batch_counter += 1

            progress.progress(processed / total_remaining)
            status.text(f"Processed {processed}/{total_remaining}")

            time.sleep(delay)

            # ===== SAVE CHECKPOINT =====
            if batch_counter >= batch_size or (time.time() - last_save_time) > 30:
                df.to_csv(OUTPUT_FILE, index=False)
                logging.info(f"💾 Checkpoint saved after {processed} rows")
                batch_counter = 0
                last_save_time = time.time()

        # FINAL SAVE
        df.to_csv(OUTPUT_FILE, index=False)
        logging.info("✅ Scraping finished")

        st.success(f"✅ Scraping finished. Processed {processed} rows.")

# ==================================================
# ENTITY TAGGING
# ==================================================
default_entities = {
    "PNLF": ["pnlf", "panin"],
    "BMRI": ["bmri", "bank mandiri"],
    "BBNI": ["bbni", "bni"],
    "ASII": ["asii", "astra"],
    "UNVR": ["unvr", "unilever"],
}

def tag_entities(row):
    text = str(row.get("title", "")).lower()
    tags = []
    for entity, keys in default_entities.items():
        if any(k in text for k in keys):
            tags.append(entity)
    return tags

df["entity_tags"] = df.apply(tag_entities, axis=1)
df["entity_tags_str"] = df["entity_tags"].apply(lambda x: ", ".join(x))

# ==================================================
# TABS
# ==================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📄 Articles",
    "📊 Scraping Stats",
    "🏷 Entity Distribution",
    "📜 Logs"
])

# ==================================================
# TAB 1 — ARTICLES
# ==================================================
with tab1:
    DISPLAY_COLUMNS = [
        "title", "source", "scrape_status",
        "retry_count", "authors", "publish_date", "original_links",
    ]
    existing = [c for c in DISPLAY_COLUMNS if c in df.columns]
    st.dataframe(df[existing], use_container_width=True)

# ==================================================
# TAB 2 — STATS
# ==================================================
with tab2:
    status_counts = df["scrape_status"].value_counts()
    st.bar_chart(status_counts)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("✅ Success", status_counts.get("ok", 0))
    col2.metric("❌ Failed", status_counts.get("failed", 0))
    col3.metric("💀 Dead", status_counts.get("dead", 0))
    col4.metric("⏳ Pending", status_counts.get("not_scraped", 0))

# ==================================================
# TAB 3 — ENTITY DIST
# ==================================================
with tab3:
    counter = Counter()
    for tags in df["entity_tags_str"].dropna():
        for t in tags.split(","):
            if t.strip():
                counter[t.strip()] += 1

    if counter:
        entity_df = pd.DataFrame(counter.items(), columns=["Entity", "Articles"])
        entity_df = entity_df.sort_values("Articles", ascending=False)
        st.bar_chart(entity_df.set_index("Entity"))
        st.dataframe(entity_df, use_container_width=True)
    else:
        st.info("No entities detected")

# ==================================================
# TAB 4 — LOGS
# ==================================================
with tab4:
    if LOG_FILE.exists():
        with open(LOG_FILE) as f:
            st.text_area("Logs", value=f.read(), height=400)
    else:
        st.info("No logs yet")


# import streamlit as st
# import pandas as pd
# from pathlib import Path
# from newspaper import Article
# from urllib.parse import urlparse
# import time
# import logging
# from collections import Counter
# from datetime import datetime

# # ==================================================
# # PAGE CONFIG
# # ==================================================
# st.set_page_config(page_title="📰 News Scraper & Entity Analytics", layout="wide")
# st.title("📰 News Scraper & Entity Analytics (Batch + Resume Safe)")

# # ==================================================
# # PATHS
# # ==================================================
# DATA_DIR = Path("data")
# LOG_DIR = Path("logs")
# DATA_DIR.mkdir(exist_ok=True)
# LOG_DIR.mkdir(exist_ok=True)

# INPUT_FILE = DATA_DIR / "news.csv"
# OUTPUT_FILE = DATA_DIR / "news_enriched.csv"
# LOG_FILE = LOG_DIR / "scraper.log"

# # ==================================================
# # LOGGING
# # ==================================================
# logging.basicConfig(
#     filename=LOG_FILE,
#     level=logging.INFO,
#     format="%(asctime)s | %(levelname)s | %(message)s",
# )

# # ==================================================
# # LOAD DATA (WITH RESUME SUPPORT)
# # ==================================================
# if OUTPUT_FILE.exists():
#     df = pd.read_csv(OUTPUT_FILE)
#     st.success("📄 Loaded checkpoint: news_enriched.csv (resume mode)")
# elif INPUT_FILE.exists():
#     df = pd.read_csv(INPUT_FILE)
#     st.info("📄 Loaded fresh input: news.csv")
# else:
#     st.error("❌ data/news.csv not found")
#     st.stop()

# if "original_links" not in df.columns:
#     st.error("❌ 'original_links' column missing")
#     st.stop()

# # ==================================================
# # SAFE COLUMN NORMALIZATION
# # ==================================================
# EXPECTED_COLUMNS = {
#     "source": "",
#     "scrape_status": "not_scraped",
#     "authors": "",
#     "publish_date": None,
#     "full_text": "",
# }

# for col, default in EXPECTED_COLUMNS.items():
#     if col not in df.columns:
#         df[col] = default

# # ==================================================
# # SOURCE EXTRACTION
# # ==================================================
# def extract_domain(url):
#     try:
#         return urlparse(str(url)).netloc.replace("www.", "")
#     except Exception:
#         return "unknown"

# df["source"] = df["original_links"].apply(extract_domain)

# # ==================================================
# # SIDEBAR CONTROLS
# # ==================================================
# st.sidebar.header("⚙ Scraper Controls")

# delay = st.sidebar.slider("Request delay (sec)", 0.5, 5.0, 1.0, 0.5)

# batch_size = st.sidebar.number_input(
#     "Batch size (rows per save)",
#     min_value=10,
#     max_value=500,
#     value=100,
#     step=10,
# )

# resume_only_failed = st.sidebar.checkbox(
#     "Only scrape not-yet-successful rows",
#     value=True,
# )

# run_scraper = st.sidebar.button("🚀 Run Batch Scraper")

# # ==================================================
# # SCRAPER
# # ==================================================
# def scrape_article(url):
#     try:
#         article = Article(url)
#         article.download()
#         article.parse()

#         return {
#             "full_text": article.text,
#             "authors": ", ".join(article.authors),
#             "publish_date": article.publish_date,
#             "scrape_status": "ok",
#         }
#     except Exception as e:
#         logging.error(f"❌ Failed: {url} | {e}")
#         return {
#             "full_text": "",
#             "authors": "",
#             "publish_date": None,
#             "scrape_status": "failed",
#         }

# # ==================================================
# # RUN SCRAPER (BATCHED + CHECKPOINT)
# # ==================================================
# if run_scraper:
#     st.info("⏳ Batch scraping started… Safe checkpointing enabled.")

#     if resume_only_failed:
#         work_df = df[df["scrape_status"] != "ok"]
#     else:
#         work_df = df

#     total_remaining = len(work_df)

#     if total_remaining == 0:
#         st.success("✅ Nothing left to scrape.")
#     else:
#         progress = st.progress(0)
#         status = st.empty()

#         processed = 0
#         batch_counter = 0
#         batch_start_time = time.time()

#         for idx in work_df.index:
#             url = df.at[idx, "original_links"]

#             if not isinstance(url, str) or not url.startswith("http"):
#                 df.at[idx, "scrape_status"] = "invalid_url"
#                 continue

#             result = scrape_article(url)
#             for k, v in result.items():
#                 df.at[idx, k] = v

#             processed += 1
#             batch_counter += 1

#             progress.progress(processed / total_remaining)
#             status.text(f"Processed {processed}/{total_remaining}")

#             time.sleep(delay)

#             # ===== SAVE CHECKPOINT EVERY BATCH =====
#             if batch_counter >= batch_size:
#                 df.to_csv(OUTPUT_FILE, index=False)

#                 elapsed = time.time() - batch_start_time
#                 logging.info(
#                     f"💾 Batch saved | {batch_counter} rows | {elapsed:.1f}s"
#                 )

#                 batch_counter = 0
#                 batch_start_time = time.time()

#         # FINAL SAVE
#         df.to_csv(OUTPUT_FILE, index=False)
#         logging.info("✅ Scraping run finished")

#         st.success(f"✅ Scraping finished. Processed {processed} rows.")

# # ==================================================
# # ENTITY TAGGING
# # ==================================================
# default_entities = {
#     "PNLF": ["pnlf", "panin"],
#     "BMRI": ["bmri", "bank mandiri"],
#     "BBNI": ["bbni", "bni"],
#     "ASII": ["asii", "astra"],
#     "UNVR": ["unvr", "unilever"],
# }

# def tag_entities(row):
#     text = str(row.get("title", "")).lower()
#     tags = []
#     for entity, keys in default_entities.items():
#         if any(k in text for k in keys):
#             tags.append(entity)
#     return tags

# df["entity_tags"] = df.apply(tag_entities, axis=1)
# df["entity_tags_str"] = df["entity_tags"].apply(lambda x: ", ".join(x))

# # ==================================================
# # TABS
# # ==================================================
# tab1, tab2, tab3, tab4 = st.tabs([
#     "📄 Articles",
#     "📊 Scraping Stats",
#     "🏷 Entity Distribution",
#     "📜 Logs"
# ])

# # ==================================================
# # TAB 1
# # ==================================================
# with tab1:
#     DISPLAY_COLUMNS = [
#         "title", "source", "scrape_status",
#         "authors", "publish_date", "original_links",
#     ]
#     existing = [c for c in DISPLAY_COLUMNS if c in df.columns]
#     st.dataframe(df[existing], use_container_width=True)

# # ==================================================
# # TAB 2
# # ==================================================
# with tab2:
#     status_counts = df["scrape_status"].value_counts()
#     st.bar_chart(status_counts)

#     col1, col2, col3 = st.columns(3)
#     col1.metric("✅ Success", status_counts.get("ok", 0))
#     col2.metric("❌ Failed", status_counts.get("failed", 0))
#     col3.metric("⏳ Pending", status_counts.get("not_scraped", 0))

# # ==================================================
# # TAB 3
# # ==================================================
# with tab3:
#     counter = Counter()
#     for tags in df["entity_tags_str"].dropna():
#         for t in tags.split(","):
#             if t.strip():
#                 counter[t.strip()] += 1

#     if counter:
#         entity_df = pd.DataFrame(counter.items(), columns=["Entity", "Articles"])
#         entity_df = entity_df.sort_values("Articles", ascending=False)
#         st.bar_chart(entity_df.set_index("Entity"))
#         st.dataframe(entity_df, use_container_width=True)
#     else:
#         st.info("No entities detected")

# # ==================================================
# # TAB 4
# # ==================================================
# with tab4:
#     if LOG_FILE.exists():
#         with open(LOG_FILE) as f:
#             st.text_area("Logs", value=f.read(), height=400)
#     else:
#         st.info("No logs yet")


# import streamlit as st
# import pandas as pd
# from pathlib import Path
# from newspaper import Article
# from urllib.parse import urlparse
# import time
# import logging
# from collections import Counter

# # ==================================================
# # PAGE CONFIG
# # ==================================================
# st.set_page_config(
#     page_title="📰 News Scraper & Entity Analytics",
#     layout="wide"
# )

# st.title("📰 News Scraper & Entity Analytics")
# st.caption("Scrape full articles from original_links and analyze entity coverage")

# # ==================================================
# # PATHS
# # ==================================================
# DATA_DIR = Path("data")
# LOG_DIR = Path("logs")

# DATA_DIR.mkdir(exist_ok=True)
# LOG_DIR.mkdir(exist_ok=True)

# INPUT_FILE = DATA_DIR / "news.csv"
# OUTPUT_FILE = DATA_DIR / "news_enriched.csv"
# LOG_FILE = LOG_DIR / "scraper.log"

# # ==================================================
# # LOGGING
# # ==================================================
# logging.basicConfig(
#     filename=LOG_FILE,
#     level=logging.INFO,
#     format="%(asctime)s | %(levelname)s | %(message)s",
# )

# # ==================================================
# # LOAD DATA
# # ==================================================
# if not INPUT_FILE.exists():
#     st.error("❌ data/news.csv not found")
#     st.stop()

# df = pd.read_csv(INPUT_FILE)

# if "original_links" not in df.columns:
#     st.error("❌ 'original_links' column missing in CSV")
#     st.stop()

# # ==================================================
# # SAFE COLUMN NORMALIZATION (CRITICAL FIX)
# # ==================================================
# EXPECTED_COLUMNS = {
#     "source": "",
#     "scrape_status": "not_scraped",
#     "authors": "",
#     "publish_date": None,
#     "full_text": "",
# }

# for col, default in EXPECTED_COLUMNS.items():
#     if col not in df.columns:
#         df[col] = default

# # ==================================================
# # SOURCE EXTRACTION
# # ==================================================
# def extract_domain(url):
#     try:
#         return urlparse(str(url)).netloc.replace("www.", "")
#     except Exception:
#         return "unknown"

# df["source"] = df["original_links"].apply(extract_domain)

# # ==================================================
# # SIDEBAR CONTROLS
# # ==================================================
# st.sidebar.header("⚙ Scraper Controls")

# delay = st.sidebar.slider(
#     "Request delay (seconds)",
#     min_value=0.5,
#     max_value=5.0,
#     value=1.0,
#     step=0.5
# )

# resume_only_failed = st.sidebar.checkbox(
#     "Resume only failed / not scraped",
#     value=True
# )

# run_scraper = st.sidebar.button("🚀 Run Scraper")

# # ==================================================
# # SCRAPER FUNCTION
# # ==================================================
# def scrape_article(url):
#     try:
#         article = Article(url)
#         article.download()
#         article.parse()

#         return {
#             "full_text": article.text,
#             "authors": ", ".join(article.authors),
#             "publish_date": article.publish_date,
#             "scrape_status": "ok",
#         }

#     except Exception as e:
#         logging.error(f"❌ Failed: {url} | {e}")
#         return {
#             "full_text": "",
#             "authors": "",
#             "publish_date": None,
#             "scrape_status": "failed",
#         }

# # ==================================================
# # RUN SCRAPER
# # ==================================================
# if run_scraper:
#     st.info("⏳ Scraping started…")

#     progress = st.progress(0)
#     status_box = st.empty()

#     total = len(df)
#     updated_rows = 0

#     for i, row in df.iterrows():
#         if resume_only_failed and row["scrape_status"] == "ok":
#             progress.progress((i + 1) / total)
#             continue

#         url = row["original_links"]

#         if not isinstance(url, str) or not url.startswith("http"):
#             df.at[i, "scrape_status"] = "invalid_url"
#             continue

#         result = scrape_article(url)

#         for k, v in result.items():
#             df.at[i, k] = v

#         updated_rows += 1
#         progress.progress((i + 1) / total)
#         status_box.text(f"Scraping {i + 1}/{total}")

#         time.sleep(delay)

#     df.to_csv(OUTPUT_FILE, index=False)
#     st.success(f"✅ Scraping finished ({updated_rows} updated)")

# # ==================================================
# # LOAD ENRICHED DATA IF EXISTS
# # ==================================================
# if OUTPUT_FILE.exists():
#     df = pd.read_csv(OUTPUT_FILE)
#     st.success("📄 Enriched dataset loaded")

# # ==================================================
# # ENTITY DICTIONARY (TITLE-BASED)
# # ==================================================
# default_entities = {
#     "PNLF": ["pnlf", "panin"],
#     "BMRI": ["bmri", "bank mandiri"],
#     "BBNI": ["bbni", "bni"],
#     "ASII": ["asii", "astra"],
#     "UNVR": ["unvr", "unilever"],
# }

# def tag_entities(row):
#     text = str(row.get("title", "")).lower()
#     tags = []
#     for entity, keywords in default_entities.items():
#         if any(k in text for k in keywords):
#             tags.append(entity)
#     return tags

# df["entity_tags"] = df.apply(tag_entities, axis=1)
# df["entity_tags_str"] = df["entity_tags"].apply(lambda x: ", ".join(x))

# # ==================================================
# # TABS
# # ==================================================
# tab1, tab2, tab3, tab4 = st.tabs([
#     "📄 Articles",
#     "📊 Scraping Stats",
#     "🏷 Entity Distribution",
#     "📜 Logs"
# ])

# # ==================================================
# # TAB 1 — ARTICLES
# # ==================================================
# with tab1:
#     st.subheader("📄 Articles")

#     DISPLAY_COLUMNS = [
#         "title",
#         "source",
#         "scrape_status",
#         "authors",
#         "publish_date",
#         "original_links",
#     ]

#     existing_cols = [c for c in DISPLAY_COLUMNS if c in df.columns]

#     st.dataframe(
#         df[existing_cols],
#         use_container_width=True
#     )

# # ==================================================
# # TAB 2 — SCRAPING STATS
# # ==================================================
# with tab2:
#     st.subheader("📊 Scraping Status")

#     status_counts = df["scrape_status"].value_counts()
#     st.bar_chart(status_counts)

#     col1, col2, col3 = st.columns(3)
#     col1.metric("✅ Success", status_counts.get("ok", 0))
#     col2.metric("❌ Failed", status_counts.get("failed", 0))
#     col3.metric("⏳ Not Scraped", status_counts.get("not_scraped", 0))

# # ==================================================
# # TAB 3 — ENTITY DISTRIBUTION
# # ==================================================
# with tab3:
#     st.subheader("🏷 Entity Coverage")

#     counter = Counter()

#     for tags in df["entity_tags_str"].dropna():
#         for t in tags.split(","):
#             if t.strip():
#                 counter[t.strip()] += 1

#     if counter:
#         entity_df = (
#             pd.DataFrame(counter.items(), columns=["Entity", "Articles"])
#             .sort_values("Articles", ascending=False)
#         )

#         st.bar_chart(entity_df.set_index("Entity"))
#         st.dataframe(entity_df, use_container_width=True)
#     else:
#         st.info("No entities detected")

# # ==================================================
# # TAB 4 — LOGS
# # ==================================================
# with tab4:
#     st.subheader("📜 Scraper Logs")

#     if LOG_FILE.exists():
#         with open(LOG_FILE) as f:
#             st.text_area(
#                 "Logs",
#                 value=f.read(),
#                 height=400
#             )
#     else:
#         st.info("No logs yet")


# import streamlit as st
# import pandas as pd
# from pathlib import Path
# from newspaper import Article
# import time
# import logging
# from collections import Counter

# # ==================================================
# # PAGE CONFIG
# # ==================================================
# st.set_page_config(
#     page_title="📰 News Scraper & Entity Analytics",
#     layout="wide"
# )

# st.title("📰 News Scraper & Entity Distribution Dashboard")
# st.caption("Scrape full articles, log failures, and analyze entity coverage")

# # ==================================================
# # PATHS
# # ==================================================
# DATA_DIR = Path("data")
# LOG_DIR = Path("logs")

# DATA_DIR.mkdir(exist_ok=True)
# LOG_DIR.mkdir(exist_ok=True)

# INPUT_FILE = DATA_DIR / "news.csv"
# OUTPUT_FILE = DATA_DIR / "news_enriched.csv"
# LOG_FILE = LOG_DIR / "scraper.log"

# # ==================================================
# # LOGGING
# # ==================================================
# logging.basicConfig(
#     filename=LOG_FILE,
#     level=logging.INFO,
#     format="%(asctime)s | %(levelname)s | %(message)s",
# )

# # ==================================================
# # LOAD DATA
# # ==================================================
# if not INPUT_FILE.exists():
#     st.error("❌ data/news.csv not found")
#     st.stop()

# df = pd.read_csv(INPUT_FILE)

# if "original_links" not in df.columns:
#     st.error("❌ 'original_links' column missing")
#     st.stop()

# st.success(f"✅ Loaded {len(df)} articles")

# # ==================================================
# # SIDEBAR CONTROLS
# # ==================================================
# st.sidebar.header("⚙ Scraper Controls")

# delay = st.sidebar.slider(
#     "Request delay (seconds)",
#     min_value=0.5,
#     max_value=5.0,
#     value=1.0,
#     step=0.5
# )

# run_scraper = st.sidebar.button("🚀 Run Scraper")

# # ==================================================
# # SCRAPER FUNCTION
# # ==================================================
# def scrape_article(url):
#     try:
#         article = Article(url)
#         article.download()
#         article.parse()

#         return {
#             "full_text": article.text,
#             "authors": ", ".join(article.authors),
#             "publish_date": article.publish_date,
#             "top_image": article.top_image,
#             "scrape_status": "ok",
#         }

#     except Exception as e:
#         logging.error(f"❌ Failed: {url} | {e}")
#         return {
#             "full_text": "",
#             "authors": "",
#             "publish_date": None,
#             "top_image": "",
#             "scrape_status": "failed",
#         }

# # ==================================================
# # RUN SCRAPER
# # ==================================================
# if run_scraper:
#     st.info("⏳ Scraping started…")

#     progress = st.progress(0)
#     status_box = st.empty()

#     results = []

#     for i, row in df.iterrows():
#         url = row["original_links"]

#         if not isinstance(url, str) or not url.startswith("http"):
#             results.append({
#                 "full_text": "",
#                 "authors": "",
#                 "publish_date": None,
#                 "top_image": "",
#                 "scrape_status": "invalid_url",
#             })
#             continue

#         result = scrape_article(url)
#         results.append(result)

#         progress.progress((i + 1) / len(df))
#         status_box.text(f"Scraping {i + 1}/{len(df)}")

#         time.sleep(delay)

#     enriched = pd.concat(
#         [df.reset_index(drop=True), pd.DataFrame(results)],
#         axis=1
#     )

#     enriched.to_csv(OUTPUT_FILE, index=False)
#     st.success("✅ Scraping finished and saved")

# # ==================================================
# # LOAD ENRICHED DATA IF EXISTS
# # ==================================================
# if OUTPUT_FILE.exists():
#     df = pd.read_csv(OUTPUT_FILE)
#     st.success("📄 Enriched dataset loaded")

# # ==================================================
# # TABS
# # ==================================================
# tab1, tab2, tab3, tab4 = st.tabs([
#     "📄 Article Data",
#     "📊 Scraping Stats",
#     "🏷 Entity Distribution",
#     "📜 Logs"
# ])

# # ==================================================
# # TAB 1 — DATA
# # ==================================================
# with tab1:
#     st.subheader("📄 Articles")

#     st.dataframe(
#         df[
#             [
#                 "title",
#                 "source",
#                 "scrape_status",
#                 "authors",
#                 "publish_date",
#                 "original_links",
#             ]
#         ],
#         use_container_width=True
#     )

# # ==================================================
# # TAB 2 — SCRAPE STATS
# # ==================================================
# with tab2:
#     st.subheader("📊 Scraping Status")

#     if "scrape_status" in df.columns:
#         status_counts = df["scrape_status"].value_counts()
#         st.bar_chart(status_counts)

#         col1, col2 = st.columns(2)
#         col1.metric("✅ Success", status_counts.get("ok", 0))
#         col2.metric("❌ Failed", status_counts.get("failed", 0))

# # ==================================================
# # TAB 3 — ENTITY DISTRIBUTION
# # ==================================================
# with tab3:
#     st.subheader("🏷 Entity Coverage")

#     if "entity_tags_str" in df.columns:
#         counter = Counter()

#         for tags in df["entity_tags_str"].dropna():
#             for t in tags.split(","):
#                 counter[t.strip()] += 1

#         entity_df = (
#             pd.DataFrame(counter.items(), columns=["Entity", "Articles"])
#             .sort_values("Articles", ascending=False)
#         )

#         st.bar_chart(entity_df.set_index("Entity"))
#         st.dataframe(entity_df, use_container_width=True)

#     else:
#         st.warning("⚠ entity_tags_str column not found")

# # ==================================================
# # TAB 4 — LOGS
# # ==================================================
# with tab4:
#     st.subheader("📜 Scraper Logs")

#     if LOG_FILE.exists():
#         with open(LOG_FILE) as f:
#             st.text_area(
#                 "Logs",
#                 value=f.read(),
#                 height=400
#             )
#     else:
#         st.info("No logs yet")
```

## 📁 `pages/05_Company_News_Viewer.py`

```python
import streamlit as st
import pandas as pd
import json
from pathlib import Path
from urllib.parse import urlparse

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="🏢 Company News Explorer",
    layout="wide"
)

st.title("🏢 Company-based News Explorer")
st.caption("Browse, filter, and read full news articles grouped by company/entity")

# --------------------------------------------------
# Paths
# --------------------------------------------------
DATA_FILE = Path("data/news_enriched.csv")
ENTITY_PATH = Path("data/default_entities.json")

# --------------------------------------------------
# Load Data
# --------------------------------------------------
if not DATA_FILE.exists():
    st.error("❌ data/news_enriched.csv not found")
    st.stop()

df = pd.read_csv(DATA_FILE)

# --------------------------------------------------
# Clean Garbage Columns
# --------------------------------------------------
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# --------------------------------------------------
# Load Shared Entity Mapping
# --------------------------------------------------
if not ENTITY_PATH.exists():
    st.error("❌ data/default_entities.json not found")
    st.stop()

with open(ENTITY_PATH, "r", encoding="utf-8") as f:
    default_entities = json.load(f)

# --------------------------------------------------
# Sidebar — Entity Config Editor
# --------------------------------------------------
st.sidebar.header("🏷 Company Tag Configuration")

entity_dict = {}

for entity, keywords in default_entities.items():
    kw = st.sidebar.text_input(
        f"{entity} keywords",
        value=", ".join(keywords)
    )
    entity_dict[entity] = [k.strip().lower() for k in kw.split(",") if k.strip()]

if st.sidebar.button("💾 Save Entity Mapping"):
    with open(ENTITY_PATH, "w", encoding="utf-8") as f:
        json.dump(entity_dict, f, indent=2, ensure_ascii=False)
    st.sidebar.success("Saved to data/default_entities.json")

# --------------------------------------------------
# Date Normalization
# --------------------------------------------------
if "isoDate" in df.columns:
    df["date_parsed"] = pd.to_datetime(df["isoDate"], errors="coerce", utc=True)
elif "publish_date" in df.columns:
    df["date_parsed"] = pd.to_datetime(df["publish_date"], errors="coerce", utc=True)
else:
    df["date_parsed"] = pd.NaT

df["date_parsed"] = df["date_parsed"].dt.tz_localize(None)
df = df.dropna(subset=["date_parsed"])

df["year"] = df["date_parsed"].dt.year
df["month"] = df["date_parsed"].dt.to_period("M").astype(str)

# --------------------------------------------------
# Source Extraction
# --------------------------------------------------
def extract_domain(url):
    try:
        return urlparse(str(url)).netloc.replace("www.", "")
    except Exception:
        return "unknown"

if "original_links" in df.columns:
    df["source"] = df["original_links"].apply(extract_domain)
elif "link" in df.columns:
    df["source"] = df["link"].apply(extract_domain)
else:
    df["source"] = "unknown"

# --------------------------------------------------
# Entity Tagging (Cached)
# --------------------------------------------------
@st.cache_data(show_spinner=False)
def tag_entities_dataframe(df, entity_dict):
    def tag_row(row):
        text = (
            str(row.get("title", "")) + " " +
            str(row.get("contentSnippet", "")) + " " +
            str(row.get("full_text", ""))
        ).lower()

        tags = []
        for entity, keywords in entity_dict.items():
            if any(k in text for k in keywords):
                tags.append(entity)
        return tags

    df = df.copy()
    df["entity_tags"] = df.apply(tag_row, axis=1)
    df["entity_tags_str"] = df["entity_tags"].apply(lambda x: ", ".join(x))
    return df

df = tag_entities_dataframe(df, entity_dict)

df_exploded = df.explode("entity_tags")
df_exploded = df_exploded[df_exploded["entity_tags"].notna()]

# --------------------------------------------------
# Tabs
# --------------------------------------------------
tab1, tab2, tab3 = st.tabs(
    ["🏢 Company Overview", "📈 Company Trends", "📰 Company News & Full Text"]
)

# --------------------------------------------------
# 🏢 Company Overview
# --------------------------------------------------
with tab1:
    st.subheader("🏢 Articles per Company")

    counts = (
        df_exploded.groupby("entity_tags")
        .size()
        .reset_index(name="articles")
        .sort_values("articles", ascending=False)
    )

    col1, col2 = st.columns([2, 1])

    with col1:
        if not counts.empty:
            st.bar_chart(counts.set_index("entity_tags")["articles"])
        else:
            st.info("No entity matches found.")

    with col2:
        st.dataframe(counts, use_container_width=True)

# --------------------------------------------------
# 📈 Company Trends
# --------------------------------------------------
with tab2:
    st.subheader("📈 News Trend for Selected Company")

    companies = sorted(df_exploded["entity_tags"].dropna().unique())

    selected_company = st.selectbox(
        "Select company",
        options=companies if companies else []
    )

    if selected_company:
        comp_df = df_exploded[df_exploded["entity_tags"] == selected_company]

        monthly = (
            comp_df.groupby("month")
            .size()
            .reset_index(name="count")
            .sort_values("month")
        )

        col1, col2 = st.columns([2, 1])

        with col1:
            st.line_chart(monthly.set_index("month")["count"])

        with col2:
            st.dataframe(monthly, use_container_width=True)

# --------------------------------------------------
# 📰 Company News + Full Text Viewer
# --------------------------------------------------
with tab3:
    st.subheader("📰 Browse News by Company")

    selected_entities = st.multiselect(
        "Filter by company",
        options=sorted(entity_dict.keys())
    )

    filtered = df.copy()

    if selected_entities:
        filtered = filtered[
            filtered["entity_tags"].apply(
                lambda tags: any(e in tags for e in selected_entities)
            )
        ]

    sort_by = st.selectbox("Sort by", ["Newest", "Oldest"])
    filtered = filtered.sort_values(
        "date_parsed", ascending=(sort_by == "Oldest")
    )

    # --- Article selector ---
    st.markdown("### 📄 Select Article")

    article_labels = (
        filtered["title"].fillna("Untitled") +
        " — " +
        filtered["date_parsed"].dt.strftime("%Y-%m-%d")
    )

    selected_idx = st.selectbox(
        "Choose article to read full text",
        options=filtered.index,
        format_func=lambda i: article_labels.loc[i]
    )

    article = filtered.loc[selected_idx]

    # --- Metadata ---
    st.markdown("### 🧾 Article Metadata")

    meta_col1, meta_col2, meta_col3 = st.columns(3)

    with meta_col1:
        st.write("**Date:**", article["date_parsed"])
        st.write("**Source:**", article.get("source", "unknown"))

    with meta_col2:
        st.write("**Entities:**", article.get("entity_tags_str", ""))

    with meta_col3:
        if "link" in article and pd.notna(article["link"]):
            st.markdown(f"**Link:** [Open article]({article['link']})")

    # --- Full Text ---
    st.markdown("### 📰 Full Article Text")

    full_text = article.get("full_text") or article.get("contentSnippet") or ""
    st.text_area(
        "Full Text",
        value=str(full_text),
        height=400
    )

    # --- Compact Table Below ---
    st.markdown("### 📋 Filtered Article List")

    show_cols = [
        c for c in [
            "title",
            "date_parsed",
            "source",
            "entity_tags_str"
        ]
        if c in filtered.columns
    ]

    st.dataframe(filtered[show_cols], use_container_width=True)


# import streamlit as st
# import pandas as pd
# import json
# from pathlib import Path
# from urllib.parse import urlparse

# # --------------------------------------------------
# # Page Config
# # --------------------------------------------------
# st.set_page_config(
#     page_title="🏢 Company News Explorer",
#     layout="wide"
# )

# st.title("🏢 Company-based News Explorer")
# st.caption("Browse and analyze news articles grouped by company/entity")

# # --------------------------------------------------
# # Paths
# # --------------------------------------------------
# DATA_FILE = Path("data/news_enriched.csv")
# ENTITY_PATH = Path("data/default_entities.json")

# # --------------------------------------------------
# # Load Data
# # --------------------------------------------------
# if not DATA_FILE.exists():
#     st.error("❌ data/news_enriched.csv not found")
#     st.stop()

# df = pd.read_csv(DATA_FILE)

# # --------------------------------------------------
# # Clean Garbage Columns
# # --------------------------------------------------
# df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# # --------------------------------------------------
# # Load Shared Entity Mapping
# # --------------------------------------------------
# if not ENTITY_PATH.exists():
#     st.error("❌ data/default_entities.json not found")
#     st.stop()

# with open(ENTITY_PATH, "r", encoding="utf-8") as f:
#     default_entities = json.load(f)

# # --------------------------------------------------
# # Sidebar — Entity Config Editor
# # --------------------------------------------------
# st.sidebar.header("🏷 Company Tag Configuration")

# entity_dict = {}

# for entity, keywords in default_entities.items():
#     kw = st.sidebar.text_input(
#         f"{entity} keywords",
#         value=", ".join(keywords)
#     )
#     entity_dict[entity] = [k.strip().lower() for k in kw.split(",") if k.strip()]

# if st.sidebar.button("💾 Save Entity Mapping"):
#     with open(ENTITY_PATH, "w", encoding="utf-8") as f:
#         json.dump(entity_dict, f, indent=2, ensure_ascii=False)
#     st.sidebar.success("Saved to data/default_entities.json")

# # --------------------------------------------------
# # Date Normalization (SAFE)
# # --------------------------------------------------
# if "isoDate" in df.columns:
#     df["date_parsed"] = pd.to_datetime(df["isoDate"], errors="coerce", utc=True)
# elif "publish_date" in df.columns:
#     df["date_parsed"] = pd.to_datetime(df["publish_date"], errors="coerce", utc=True)
# else:
#     df["date_parsed"] = pd.NaT

# df["date_parsed"] = df["date_parsed"].dt.tz_localize(None)
# df = df.dropna(subset=["date_parsed"])

# df["year"] = df["date_parsed"].dt.year
# df["month"] = df["date_parsed"].dt.to_period("M").astype(str)

# # --------------------------------------------------
# # Source Extraction
# # --------------------------------------------------
# def extract_domain(url):
#     try:
#         return urlparse(str(url)).netloc.replace("www.", "")
#     except Exception:
#         return "unknown"

# if "original_links" in df.columns:
#     df["source"] = df["original_links"].apply(extract_domain)
# elif "link" in df.columns:
#     df["source"] = df["link"].apply(extract_domain)
# else:
#     df["source"] = "unknown"

# # --------------------------------------------------
# # Entity Tagging
# # --------------------------------------------------
# @st.cache_data(show_spinner=False)
# def tag_entities_dataframe(df, entity_dict):
#     def tag_row(row):
#         text = (
#             str(row.get("title", "")) + " " +
#             str(row.get("contentSnippet", "")) + " " +
#             str(row.get("full_text", ""))
#         ).lower()

#         tags = []
#         for entity, keywords in entity_dict.items():
#             if any(k in text for k in keywords):
#                 tags.append(entity)
#         return tags

#     df = df.copy()
#     df["entity_tags"] = df.apply(tag_row, axis=1)
#     df["entity_tags_str"] = df["entity_tags"].apply(lambda x: ", ".join(x))
#     return df

# df = tag_entities_dataframe(df, entity_dict)

# df_exploded = df.explode("entity_tags")
# df_exploded = df_exploded[df_exploded["entity_tags"].notna()]

# # --------------------------------------------------
# # Tabs
# # --------------------------------------------------
# tab1, tab2, tab3 = st.tabs(
#     ["🏢 Company Overview", "📈 Company Trends", "📰 Company News Browser"]
# )

# # --------------------------------------------------
# # 🏢 Company Overview
# # --------------------------------------------------
# with tab1:
#     st.subheader("🏢 Articles per Company")

#     counts = (
#         df_exploded.groupby("entity_tags")
#         .size()
#         .reset_index(name="articles")
#         .sort_values("articles", ascending=False)
#     )

#     col1, col2 = st.columns([2, 1])

#     with col1:
#         if not counts.empty:
#             st.bar_chart(counts.set_index("entity_tags")["articles"])
#         else:
#             st.info("No entity matches found.")

#     with col2:
#         st.dataframe(counts, use_container_width=True)

# # --------------------------------------------------
# # 📈 Company Trends
# # --------------------------------------------------
# with tab2:
#     st.subheader("📈 News Trend for Selected Company")

#     companies = sorted(df_exploded["entity_tags"].dropna().unique())

#     selected_company = st.selectbox(
#         "Select company",
#         options=companies if companies else []
#     )

#     if selected_company:
#         comp_df = df_exploded[df_exploded["entity_tags"] == selected_company]

#         monthly = (
#             comp_df.groupby("month")
#             .size()
#             .reset_index(name="count")
#             .sort_values("month")
#         )

#         col1, col2 = st.columns([2, 1])

#         with col1:
#             st.line_chart(monthly.set_index("month")["count"])

#         with col2:
#             st.dataframe(monthly, use_container_width=True)

# # --------------------------------------------------
# # 📰 Company News Browser
# # --------------------------------------------------
# with tab3:
#     st.subheader("📰 Browse News by Company")

#     selected_entities = st.multiselect(
#         "Filter by company",
#         options=sorted(entity_dict.keys())
#     )

#     filtered = df.copy()

#     if selected_entities:
#         filtered = filtered[
#             filtered["entity_tags"].apply(
#                 lambda tags: any(e in tags for e in selected_entities)
#             )
#         ]

#     sort_by = st.selectbox(
#         "Sort by",
#         ["Newest", "Oldest"]
#     )

#     filtered = filtered.sort_values(
#         "date_parsed", ascending=(sort_by == "Oldest")
#     )

#     show_cols = [
#         c for c in [
#             "title",
#             "date_parsed",
#             "source",
#             "entity_tags_str",
#             "link",
#             "original_links"
#         ]
#         if c in filtered.columns
#     ]

#     st.dataframe(
#         filtered[show_cols],
#         use_container_width=True
#     )

#     st.caption("Articles may belong to multiple companies")
```

## 📁 `pages/06_News_Data_Inspector.py`

```python
import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="🧪 News Dataset Inspector",
    layout="wide"
)

st.title("🧪 News Dataset Inspector — news_enriched.csv")
st.caption("Parse, audit, and inspect all fields in the enriched news dataset")

# --------------------------------------------------
# Load Data
# --------------------------------------------------
DATA_FILE = Path("data/news_enriched.csv")

if not DATA_FILE.exists():
    st.error("❌ data/news_enriched.csv not found")
    st.stop()

@st.cache_data(show_spinner=True)
def load_data(path):
    return pd.read_csv(path)

df = load_data(DATA_FILE)

# --------------------------------------------------
# Clean Garbage Columns
# --------------------------------------------------
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# --------------------------------------------------
# Sidebar Controls
# --------------------------------------------------
st.sidebar.header("🔍 Filters")

# Date parsing
date_col = None
for c in ["isoDate", "publish_date", "publicationDate", "date"]:
    if c in df.columns:
        date_col = c
        break

if date_col:
    df["_parsed_date"] = pd.to_datetime(df[date_col], errors="coerce")
    min_d, max_d = df["_parsed_date"].min(), df["_parsed_date"].max()

    date_range = st.sidebar.date_input(
        "Date range",
        value=(min_d.date(), max_d.date()) if pd.notna(min_d) else None
    )

    if date_range and len(date_range) == 2:
        start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
        df = df[(df["_parsed_date"] >= start) & (df["_parsed_date"] <= end)]

# Text search
search_text = st.sidebar.text_input("Search in text (title/snippet/full)")

if search_text:
    mask = (
        df.get("title", "").astype(str).str.contains(search_text, case=False, na=False)
        | df.get("contentSnippet", "").astype(str).str.contains(search_text, case=False, na=False)
        | df.get("full_text", "").astype(str).str.contains(search_text, case=False, na=False)
    )
    df = df[mask]

st.sidebar.markdown(f"### 🔢 Rows after filter: {len(df)}")

# --------------------------------------------------
# Tabs
# --------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📋 Raw Table",
    "🧾 Column Info",
    "⚠ Missing Values",
    "📰 Full Record Viewer"
])

# --------------------------------------------------
# 📋 Raw Table
# --------------------------------------------------
with tab1:
    st.subheader("📋 Raw Dataset Preview")

    st.dataframe(df, use_container_width=True)

# --------------------------------------------------
# 🧾 Column Info
# --------------------------------------------------
with tab2:
    st.subheader("🧾 Column Names & Data Types")

    info_df = pd.DataFrame({
        "column": df.columns,
        "dtype": df.dtypes.astype(str),
        "non_null": df.notna().sum().values,
        "null": df.isna().sum().values
    })

    st.dataframe(info_df, use_container_width=True)

# --------------------------------------------------
# ⚠ Missing Values
# --------------------------------------------------
with tab3:
    st.subheader("⚠ Missing Value Overview")

    miss = (
        df.isna()
        .mean()
        .mul(100)
        .reset_index()
        .rename(columns={"index": "column", 0: "missing_%"} )
        .sort_values("missing_%", ascending=False)
    )

    col1, col2 = st.columns([2, 1])

    with col1:
        st.bar_chart(miss.set_index("column")["missing_%"])

    with col2:
        st.dataframe(miss, use_container_width=True)

# --------------------------------------------------
# 📰 Full Record Viewer
# --------------------------------------------------
with tab4:
    st.subheader("📰 Inspect Full Article Record")

    if len(df) == 0:
        st.info("No records available after filtering.")
    else:
        label_series = (
            df.get("title", pd.Series(["Untitled"] * len(df))).fillna("Untitled")
            + " — "
            + df.index.astype(str)
        )

        selected_idx = st.selectbox(
            "Select article",
            options=df.index.tolist(),
            format_func=lambda i: label_series.loc[i]
        )

        row = df.loc[selected_idx]

        st.markdown("### 🧾 All Fields")

        for col in df.columns:
            val = row[col]
            if col in ["full_text", "ContentHTML"]:
                st.markdown(f"**{col}**")
                st.text_area(col, value=str(val), height=250)
            else:
                st.write(f"**{col}:** {val}")

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.caption("Use this page to validate scraping, enrichment, OCR, and preprocessing stages.")
```

## 📁 `scrape_articles.py`

```python

```

## 📁 `utils/filters.py`

```python
def apply_filters(df):
    filters = st.session_state.filters

    # Date filter
    if filters["date_range"]:
        start, end = filters["date_range"]
        df = df[
            (df["isoDate_parsed"] >= pd.Timestamp(start)) &
            (df["isoDate_parsed"] <= pd.Timestamp(end) + pd.Timedelta(days=1))
        ]

    # Source filter
    if filters["sources"]:
        df = df[df["source"].isin(filters["sources"])]

    # Keyword filter
    if filters["keyword"]:
        df = df[df["title"].str.contains(filters["keyword"], case=False, na=False)]

    return df
```
