# 📦 Full Code Dump — `edtech/html_json_parser_to_python`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
https://chatgpt.com/c/696b16e5-2394-8325-8631-c9508936dd55
https://chatgpt.com/c/696b96cd-6984-8327-98a2-7f60050e51f4
https://chatgpt.com/c/696abf09-dafc-832f-a96e-8c7232380761
Yes — we can build a **Streamlit dashboard** that:

✅ Uploads an Excel file
✅ Automatically detects QS Overall Ranking and QS Subject Rankings
✅ Lets you filter by **year / subject / university**
✅ Visualizes:

"data/documentation/raw_page_docs.txt"

* Top-N universities (bar chart)
* Ranking trends (line chart)
* Per-subject ranking comparison (bar / table)

Below is a **complete working Streamlit app**.

You can save this as:

```
app.py
```

and run with:

```
streamlit run app.py
```

---

# 🎓 QS Ranking Visualizer — Streamlit App

### 📦 Install dependencies

If you don't already have them:

```
pip install streamlit pandas openpyxl plotly
```

---

## ✅ `app.py`

```python
import streamlit as st
import pandas as pd
import plotly.express as px

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="QS Ranking Visualizer",
    layout="wide"
)

st.title("🎓 QS University Ranking Visualizer")
st.caption("Visualize QS Overall Rankings and QS Rankings by Subject from Excel")

# =========================================================
# FILE UPLOAD
# =========================================================
uploaded_file = st.file_uploader(
    "📤 Upload QS Excel File",
    type=["xlsx", "xls"]
)

if not uploaded_file:
    st.info("Please upload an Excel file to begin.")
    st.stop()

# =========================================================
# LOAD EXCEL
# =========================================================
try:
    df = pd.read_excel(uploaded_file)
except Exception as e:
    st.error(f"Failed to read Excel file: {e}")
    st.stop()

st.success(f"Loaded {len(df)} rows and {len(df.columns)} columns")

with st.expander("🔍 Preview Raw Data"):
    st.dataframe(df.head(50))

# =========================================================
# COLUMN DETECTION (AUTO)
# =========================================================
def find_column(possible_names):
    for col in df.columns:
        for name in possible_names:
            if name.lower() in col.lower():
                return col
    return None

university_col = find_column(["university", "institution", "school"])
rank_col = find_column(["rank", "overall"])
subject_col = find_column(["subject", "field", "discipline"])
year_col = find_column(["year"])

st.sidebar.header("⚙️ Column Mapping")

st.sidebar.write("Detected Columns:")
st.sidebar.write(f"🏫 University: {university_col}")
st.sidebar.write(f"🏆 Rank: {rank_col}")
st.sidebar.write(f"📘 Subject: {subject_col}")
st.sidebar.write(f"📅 Year: {year_col}")

if not university_col or not rank_col:
    st.error("Could not detect required columns (University, Rank). Please rename columns.")
    st.stop()

# Clean rank column
df[rank_col] = pd.to_numeric(df[rank_col], errors="coerce")
df = df.dropna(subset=[rank_col])

# =========================================================
# FILTER CONTROLS
# =========================================================
st.sidebar.header("🎛️ Filters")

# Year filter (if exists)
if year_col:
    years = sorted(df[year_col].dropna().unique())
    selected_year = st.sidebar.selectbox("Select Year", ["All"] + list(years))
    if selected_year != "All":
        df = df[df[year_col] == selected_year]

# Subject filter (if exists)
if subject_col:
    subjects = sorted(df[subject_col].dropna().unique())
    selected_subject = st.sidebar.selectbox("Select Subject", ["All"] + list(subjects))
    if selected_subject != "All":
        df = df[df[subject_col] == selected_subject]

# Top N filter
top_n = st.sidebar.slider("Top N Universities", 5, 100, 20)

# =========================================================
# SORT DATA
# =========================================================
df_sorted = df.sort_values(rank_col).head(top_n)

# =========================================================
# OVERALL RANKING BAR CHART
# =========================================================
st.header("🏆 Top Universities Ranking")

fig_bar = px.bar(
    df_sorted,
    x=rank_col,
    y=university_col,
    orientation="h",
    title="Top Universities by Rank",
    height=700
)

fig_bar.update_layout(
    yaxis={"categoryorder": "total ascending"},
    xaxis_title="Rank",
    yaxis_title="University"
)

st.plotly_chart(fig_bar, use_container_width=True)

# =========================================================
# SUBJECT COMPARISON (IF AVAILABLE)
# =========================================================
if subject_col:
    st.header("📘 Ranking by Subject")

    subject_summary = (
        df.groupby([subject_col])[rank_col]
        .mean()
        .reset_index()
        .sort_values(rank_col)
        .head(20)
    )

    fig_subject = px.bar(
        subject_summary,
        x=rank_col,
        y=subject_col,
        orientation="h",
        title="Average Ranking per Subject (Top 20)",
        height=600
    )

    fig_subject.update_layout(
        yaxis={"categoryorder": "total ascending"},
        xaxis_title="Average Rank",
        yaxis_title="Subject"
    )

    st.plotly_chart(fig_subject, use_container_width=True)

# =========================================================
# UNIVERSITY TREND (IF YEAR EXISTS)
# =========================================================
if year_col:
    st.header("📈 University Ranking Trend")

    universities = sorted(df[university_col].unique())
    selected_unis = st.multiselect(
        "Select Universities for Trend",
        universities,
        default=universities[:3]
    )

    trend_df = df[df[university_col].isin(selected_unis)]

    if not trend_df.empty:
        fig_trend = px.line(
            trend_df,
            x=year_col,
            y=rank_col,
            color=university_col,
            markers=True,
            title="Ranking Trend Over Time"
        )

        fig_trend.update_yaxes(autorange="reversed")  # Rank 1 on top
        st.plotly_chart(fig_trend, use_container_width=True)

# =========================================================
# DATA TABLE
# =========================================================
st.header("📋 Filtered Data Table")
st.dataframe(df_sorted, use_container_width=True)

# =========================================================
# DOWNLOAD FILTERED DATA
# =========================================================
csv = df_sorted.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered CSV",
    data=csv,
    file_name="qs_filtered.csv",
    mime="text/csv"
)
```

---

# 🚀 What This App Supports

✔ Upload any QS Excel file
✔ Auto-detects columns
✔ Filters:

* Year
* Subject
* Top N
  ✔ Visualizations:
* 🏆 Top ranking bar chart
* 📘 Subject ranking comparison
* 📈 Ranking trend over time
* 📋 Interactive table
  ✔ CSV export

---

# 📌 If You Want Enhancements

I can also add:

✅ Multiple Excel sheet selector
✅ World map visualization
✅ University comparison radar chart
✅ Rank distribution histograms
✅ Percentile normalization
✅ Dashboard layout with tabs
✅ Save filtered views
✅ Streamlit multipage architecture

If you share a **sample Excel structure or column names**, I can optimize it specifically for your QS dataset 👍


https://chatgpt.com/c/696ab425-bf8c-832e-9717-8580179649f0
Yes ✅
Let’s make this **fully complete and production-ready** as a **Streamlit multipage module**, not just a snippet.

You’ll get:

✔️ Working multipage layout
✔️ Schema inference
✔️ Manual schema editing
✔️ JSON validation
✔️ Schema export
✔️ Schema registry integration (optional but included)
✔️ Persistent storage

This plugs nicely into your BigFuture / registry architecture you’ve been building.

---

# 🗂️ Final Project Structure

```
bigfuture_toolkit/
│
├── Home.py                         ← Main launcher
├── pages/
│   └── 2_🧬_JSON_Schema_Builder.py ← Schema page
│
├── schemas/                        ← Saved schemas
│   └── .gitkeep
│
├── data/
│   └── registry.json              ← Schema registry
│
├── requirements.txt
```

---

# 📦 requirements.txt

```txt
streamlit
genson
jsonschema
```

Install once:

```bash
pip install -r requirements.txt
```

---

# 🏠 Home.py  (Main App Launcher)

```python
import streamlit as st

st.set_page_config(
    page_title="📊 Data Engineering Toolkit",
    layout="wide"
)

st.title("📊 Data Engineering Toolkit")
st.caption("Scraping • Schema • Registry • Validation")

st.markdown("""
Welcome 👋  

Use the sidebar to navigate between tools:

- 📦 Bulk Scraper  
- 🧬 JSON Schema Builder  
- 📊 Registry Viewer  
- ✅ Validators  

This toolkit governs your data pipelines and schemas.
""")
```

---

# 🧬 pages/2_🧬_JSON_Schema_Builder.py

````python


````

---

# ▶️ Run It

From project root:

```bash
streamlit run Home.py
````

Open sidebar → select:

> 🧬 JSON Schema Builder

---

# 🔥 Next-Level Extensions (Optional)

Given your work on:

✔️ Registry pipelines
✔️ Batch scrapers
✔️ Data validation
✔️ Schema governance

We can easily add:

🚀 Schema diff viewer
🚀 Auto-required inference from multiple JSON samples
🚀 Spark StructType export
🚀 Pydantic model generation
🚀 Batch folder validation
🚀 Data lineage graphs

Just say which direction you'd like next 👍


https://chatgpt.com/c/696a90b0-3970-832d-ac73-c1c8259e88f6

Excellent — this is exactly the right architectural move for scaling.
You’re essentially building a **pluggable extraction platform**:

> 📦 HTML Sources → 🔌 Multiple Extractors → 🧾 Structured JSON → 📚 Registry

This mirrors how serious data pipelines (Airflow, Dagster, ML feature stores, KG pipelines) are structured — very aligned with your ESG / ingestion work.

Let’s implement this cleanly.

---

# 🧱 Target Architecture

We will introduce:

### ✅ Multiple extractors

Each extractor is isolated and named explicitly.

### ✅ A central registry

`data/registry.json` becomes the source of truth:

* Which HTML folders exist
* Which extractor handles them
* Where JSON outputs go
* Schema versioning (future-proof)

---

# 📁 New Project Structure

Update your project like this:

```
html_json_parser_to_python/
├── app.py
├── README.md
├── structure_code.py

├── extractors/
│     ├── __init__.py
│     ├── extractor_bigfuture.py
│     └── extractor_generic.py   (optional future)

├── data/
│     └── registry.json

├── generated/                  (future artifacts)
│
├── html_samples/
│     ├── cambridge_admissions.html
│     ├── columbia_university_admissions.html
│     └── csu_fresno_admissions.html
│
├── html_samples_v1/
│     ├── ku_leuven_admissions.html
│     ├── mcgill_admission.html
│     └── mit_admissions.html
│
├── json_outputs/
│
└── pages/
      └── 1_🧩_HTML_to_JSON.py
```

---

# ✅ Step 1 — Move Your Current Extractor

Create folder:

```
extractors/
```

Create file:

```
extractors/extractor_bigfuture.py
```

Paste your current structured extractor there:

```python
import json
from bs4 import BeautifulSoup


def extract(html: str) -> dict:
    soup = BeautifulSoup(html, "lxml")

    result = {
        "source": "bigfuture",
        "title": None,
        "college": {},
        "admissions": {},
        "scores": {}
    }

    # -------------------------
    # Page title
    # -------------------------
    title_el = soup.select_one("title")
    result["title"] = title_el.get_text(strip=True) if title_el else None

    # -------------------------
    # Extract Next.js JSON
    # -------------------------
    next_el = soup.select_one("script#__NEXT_DATA__")
    if not next_el:
        result["error"] = "No __NEXT_DATA__ found"
        return result

    try:
        next_json = json.loads(next_el.string)
    except Exception as e:
        result["error"] = f"Failed to parse __NEXT_DATA__: {e}"
        return result

    # -------------------------
    # Navigate payload safely
    # -------------------------
    try:
        props = next_json.get("props", {}).get("pageProps", {})

        college = props.get("college", {})
        admissions = props.get("admissions", {})
        scores = props.get("scores", {})

        result["college"] = {
            "name": college.get("name"),
            "city": college.get("city"),
            "state": college.get("state"),
        }

        result["admissions"] = {
            "acceptance_rate": admissions.get("acceptanceRate"),
            "deadline": admissions.get("regularDecisionDeadline"),
            "application_fee": admissions.get("applicationFee"),
        }

        result["scores"] = {
            "sat": scores.get("sat", {}).get("range"),
            "act": scores.get("act", {}).get("range"),
        }

    except Exception as e:
        result["error"] = f"Schema navigation error: {e}"

    return result
```

---

# ✅ Step 2 — Create `data/registry.json`

Create folder:

```
data/
```

Create file:

```
data/registry.json
```

Paste this:

```json
{
  "datasets": [
    {
      "id": "bigfuture_v1",
      "description": "BigFuture college admissions pages (Next.js)",
      "html_dir": "html_samples",
      "output_dir": "json_outputs",
      "extractor": "extractors.extractor_bigfuture",
      "enabled": true,
      "schema_version": "1.0"
    },
    {
      "id": "bigfuture_v2",
      "description": "Additional BigFuture samples",
      "html_dir": "html_samples_v1",
      "output_dir": "json_outputs",
      "extractor": "extractors.extractor_bigfuture",
      "enabled": true,
      "schema_version": "1.0"
    }
  ]
}
```

This gives you:

✔️ Multiple datasets
✔️ Multiple folders
✔️ Same or different extractor
✔️ Future extensibility

---

# ✅ Step 3 — Dynamic Extractor Loader

We’ll dynamically load extractors from registry using importlib.

Add this helper inside your Streamlit page.

---

## 🔧 Add Registry Loader

Modify the top of:

```
pages/1_🧩_HTML_to_JSON.py
```

Add:

```python
import importlib
```

Add these helpers:

```python
REGISTRY_PATH = BASE_DIR / "data" / "registry.json"


def load_registry():
    with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def load_extractor(extractor_path: str):
    """
    extractor_path example:
    "extractors.extractor_bigfuture"
    """
    module = importlib.import_module(extractor_path)
    return module.extract
```

---

# ✅ Step 4 — Registry-Driven Dataset Selection UI

Replace your sidebar section with this:

```python
st.sidebar.header("📦 Dataset Registry")

registry = load_registry()
datasets = [d for d in registry["datasets"] if d.get("enabled")]

dataset_lookup = {d["id"]: d for d in datasets}

selected_dataset_id = st.sidebar.selectbox(
    "Select Dataset",
    list(dataset_lookup.keys())
)

dataset = dataset_lookup[selected_dataset_id]

HTML_DIR = BASE_DIR / dataset["html_dir"]
OUTPUT_DIR = BASE_DIR / dataset["output_dir"]
OUTPUT_DIR.mkdir(exist_ok=True)

extract = load_extractor(dataset["extractor"])
```

---

# ✅ Step 5 — Your Existing Batch Logic Still Works

The rest of your batch code can stay exactly the same:

✔️ It will now dynamically change:

* Input folder
* Output folder
* Extractor function

Based on registry selection.

---

# 🧪 What This Gives You Now

In the UI sidebar:

```
📦 Dataset Registry
[ bigfuture_v1 ▼ ]
```

Switching dataset:

✔️ Changes HTML source directory
✔️ Uses correct extractor
✔️ Saves to correct output
✔️ Same batch UI

---

# 🚀 This Scales Beautifully

Later you can add:

---

## ➕ Add New Extractor

```
extractors/
    extractor_qs_ranking.py
    extractor_times_higher_ed.py
    extractor_generic_html.py
```

---

## ➕ Register It

Just edit `data/registry.json`:

```json
{
  "id": "qs_rankings",
  "html_dir": "qs_html",
  "output_dir": "qs_json",
  "extractor": "extractors.extractor_qs_ranking",
  "enabled": true
}
```

Zero UI changes required.

---

# 🧠 This Matches Your Broader Work

This pattern mirrors:

* ✔️ Dataset registry (ML pipelines)
* ✔️ Operator abstraction (Airflow)
* ✔️ Knowledge ingestion pipelines
* ✔️ Config-driven systems
* ✔️ Scalable data tooling

You're basically building a mini ingestion platform — very consistent with your ESG GraphRAG pipeline mindset.

---

# ✅ If You Want Next

We can add:

✅ Auto-generate `registry.json`
✅ Dataset health dashboard
✅ JSON schema validation
✅ Lineage tracking
✅ Provenance metadata
✅ Vector indexing
✅ Incremental runs

Just say where you want to go next 🔥

Perfect — thanks, that clarifies the intent 👍
You don’t want a *dataset-level* registry.

You want a **file-level lineage registry** that explicitly maps:

> 🧾 JSON Output
> 📄 HTML Source
> 🔌 Extractor Used

Exactly like a provenance table.

This is a very good design choice for traceability, reproducibility, and auditing — again very aligned with your research workflows.

---

# 🎯 Desired Registry Semantics

Each record should look like:

```
json_outputs/cambridge_admissions.json
html_samples/cambridge_admissions.html
extractor_bigfuture.py
```

We’ll formalize this into structured JSON.

---

# ✅ Final `data/registry.json` Design

Create this file:

```
data/registry.json
```

### 📄 `data/registry.json`

```json
{
  "version": "1.0",
  "generated_at": "2026-01-16T18:30:00",
  "entries": [
    {
      "id": "cambridge_admissions",
      "html_source": "html_samples/cambridge_admissions.html",
      "json_output": "json_outputs/cambridge_admissions.json",
      "extractor": "extractors/extractor_bigfuture.py",
      "status": "completed"
    },
    {
      "id": "columbia_university_admissions",
      "html_source": "html_samples/columbia_university_admissions.html",
      "json_output": "json_outputs/columbia_university_admissions.json",
      "extractor": "extractors/extractor_bigfuture.py",
      "status": "completed"
    },
    {
      "id": "csu_fresno_admissions",
      "html_source": "html_samples/csu_fresno_admissions.html",
      "json_output": "json_outputs/csu_fresno_admissions.json",
      "extractor": "extractors/extractor_bigfuture.py",
      "status": "completed"
    },
    {
      "id": "ku_leuven_admissions",
      "html_source": "html_samples_v1/ku_leuven_admissions.html",
      "json_output": "json_outputs/ku_leuven_admissions.json",
      "extractor": "extractors/extractor_bigfuture.py",
      "status": "completed"
    },
    {
      "id": "mcgill_admission",
      "html_source": "html_samples_v1/mcgill_admission.html",
      "json_output": "json_outputs/mcgill_admission.json",
      "extractor": "extractors/extractor_bigfuture.py",
      "status": "completed"
    },
    {
      "id": "mit_admissions",
      "html_source": "html_samples_v1/mit_admissions.html",
      "json_output": "json_outputs/mit_admissions.json",
      "extractor": "extractors/extractor_bigfuture.py",
      "status": "completed"
    }
  ]
}
```

✔️ Human readable
✔️ Machine readable
✔️ Git diff friendly
✔️ Auditable
✔️ Extensible

---

# 🧠 Why This Schema Is Correct

Each entry explicitly captures:

| Field          | Purpose                      |
| -------------- | ---------------------------- |
| `id`           | Stable unique identifier     |
| `html_source`  | Exact input file             |
| `json_output`  | Exact output file            |
| `extractor`    | Which extractor generated it |
| `status`       | Pipeline status              |
| `generated_at` | Registry version timestamp   |

This gives you:

✅ Provenance
✅ Reproducibility
✅ Traceability
✅ Dataset lineage
✅ Debug visibility

---

# ⚙️ Bonus — Auto-Generate This Registry

Instead of manually maintaining this file, you should generate it automatically after bulk processing.

Here’s a small utility you can integrate into your Streamlit batch page.

---

## 🛠️ Registry Writer Utility

Add this somewhere in your page:

```python
from datetime import datetime

REGISTRY_PATH = BASE_DIR / "data" / "registry.json"


def update_registry(entries):
    registry = {
        "version": "1.0",
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "entries": entries
    }

    REGISTRY_PATH.parent.mkdir(exist_ok=True)

    with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
        json.dump(registry, f, indent=2, ensure_ascii=False)
```

---

## 🔁 Modify Your Batch Loop

Inside your batch run logic, create registry entries:

```python
registry_entries = []
```

Inside the loop (after saving JSON):

```python
registry_entries.append({
    "id": Path(filename).stem,
    "html_source": f"{HTML_DIR.name}/{filename}",
    "json_output": f"{OUTPUT_DIR.name}/{json_name}",
    "extractor": "extractors/extractor_bigfuture.py",
    "status": status.lower().replace(" ", "_")
})
```

After the batch finishes:

```python
update_registry(registry_entries)
st.success("📘 Registry updated.")
```

---

# 📂 Result

You will now automatically generate:

```
data/registry.json
```

Every time you run a batch.

---

# 🚀 This Enables Powerful Future Features

Later you can:

✅ Track schema versions
✅ Diff HTML vs JSON lineage
✅ Detect stale outputs
✅ Re-run only failed files
✅ Build provenance dashboards
✅ Feed into knowledge graphs
✅ Automate dataset audits

This is exactly the kind of infrastructure that scales into serious research systems.

---

# 🔥 If You Want Next

We can:

👉 Add registry viewer page
👉 Add re-run-from-registry button
👉 Add file checksum validation
👉 Add schema compatibility checks
👉 Add dataset versioning
👉 Add DAG-style lineage graph

Just say the word 😄



Yes ✅ — this is a very good idea for usability and scale.

You want a **Streamlit UI** where:

✔️ HTML sources are selectable from a **dropdown** (links or stored files)
✔️ JSON target is pasted as **text input**
✔️ Click button → **auto-generate Python extraction code**
✔️ Preview selectors + generated code
✔️ Download `.py` extractor

This fits perfectly with your existing Streamlit tooling (batch scrapers, registry JSON, etc.).

---

# 🧱 UI Design

```
┌─────────────────────────────────────────┐
│  🔽 Select HTML Source (dropdown)        │
│  [bigfuture_mit.html ▼]                  │
│                                          │
│  📄 HTML Preview (scrollable)            │
│  --------------------------------------  │
│                                          │
│  🧾 JSON Target (paste here)              │
│  { "name": "...", "url": "..." }          │
│                                          │
│  [ 🚀 Generate Extractor ]               │
│                                          │
│  ✅ Learned Selectors                     │
│  ✅ Generated Python Code                │
│  [ ⬇️ Download extractor.py ]             │
└─────────────────────────────────────────┘
```

---

# 📁 Folder Structure (Recommended)

```
extractor_app/
│
├── app.py
├── html_samples/
│     ├── mit.html
│     ├── stanford.html
│     └── harvard.html
│
└── generated/
```

You can later connect this to your scraper outputs.

---

# ✅ Complete Streamlit App

Copy this into `app.py`.

```python

```

---

# ▶️ How to Run

```bash
mkdir html_samples
# Put your HTML files inside html_samples/

streamlit run app.py
```

---

# ✨ What You Can Do Next

Because you already build:

* batch scrapers
* registry.json
* Streamlit pipelines
* dataset normalization

You can extend this:

### 🚀 Upgrade Ideas

✅ Auto-detect repeating lists
✅ Multi-record extraction code generation
✅ Selector confidence scoring
✅ Save schema per domain
✅ Auto-test generated extractor
✅ Connect to your BigFuture scraping registry

---

# 🎯 If You Want

I can also give you:

👉 A version where:

* Dropdown contains **URLs (live fetch)** instead of files
* HTML is auto-downloaded
* JSON schema versions are stored
* Extractor versioning
* Batch generation

Just say what direction you want next 👍
# json_html_to_python
```

## 📁 `app.py`

```python
import streamlit as st
from pathlib import Path
from bs4 import BeautifulSoup
import json
import re

# ======================================
# CONFIG
# ======================================

HTML_DIR = Path("html_samples")
HTML_DIR.mkdir(exist_ok=True)
GENERATED_DIR = Path("generated")
GENERATED_DIR.mkdir(exist_ok=True)

st.set_page_config(page_title="🧠 HTML → JSON → Python Extractor", layout="wide")
st.title("🧠 HTML → JSON → Python Code Generator")

# ======================================
# UTILS
# ======================================

def normalize(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def find_matching_node(value, soup):
    target = normalize(str(value))

    for el in soup.find_all(True):
        text = normalize(el.get_text(" ", strip=True))
        if target and target in text:
            return el, "text"

        for attr in ["href", "src", "title"]:
            if el.has_attr(attr):
                if target in normalize(el[attr]):
                    return el, attr

    return None, None


def css_path(el):
    path = []

    while el and el.name != "[document]":
        selector = el.name

        if el.get("id"):
            selector += f"#{el['id']}"
            path.insert(0, selector)
            break

        elif el.get("class"):
            selector += "." + ".".join(el.get("class")[:2])

        else:
            index = 1
            for sib in el.previous_siblings:
                if getattr(sib, "name", None) == el.name:
                    index += 1
            selector += f":nth-of-type({index})"

        path.insert(0, selector)
        el = el.parent

    return " > ".join(path)


def learn_schema(data, soup, prefix=""):
    schema = {}

    if isinstance(data, dict):
        for k, v in data.items():
            key = f"{prefix}.{k}" if prefix else k
            schema.update(learn_schema(v, soup, key))

    elif isinstance(data, list) and data:
        schema.update(learn_schema(data[0], soup, prefix + "[]"))

    else:
        node, attr = find_matching_node(data, soup)
        if not node:
            return {}

        schema[prefix] = {
            "selector": css_path(node),
            "attr": attr
        }

    return schema


def generate_extractor(schema):
    lines = []

    lines.append("from bs4 import BeautifulSoup")
    lines.append("")
    lines.append("def extract(html):")
    lines.append("    soup = BeautifulSoup(html, 'lxml')")
    lines.append("    data = {}")
    lines.append("")

    for field, rule in schema.items():
        selector = rule["selector"]
        attr = rule["attr"]

        lines.append(f"    el = soup.select_one({selector!r})")
        lines.append("    if el:")
        if attr == "text":
            lines.append(f"        data[{field!r}] = el.get_text(strip=True)")
        else:
            lines.append(f"        data[{field!r}] = el.get({attr!r})")
        lines.append("    else:")
        lines.append(f"        data[{field!r}] = None")
        lines.append("")

    lines.append("    return data")

    return "\n".join(lines)

# ======================================
# SIDEBAR — HTML DROPDOWN
# ======================================

st.sidebar.header("📂 HTML Source Selector")

html_files = sorted(HTML_DIR.glob("*.html"))

if not html_files:
    st.sidebar.warning("No HTML files found in html_samples/")
    st.stop()

selected_file = st.sidebar.selectbox(
    "Select HTML file",
    html_files,
    format_func=lambda p: p.name
)

html_text = selected_file.read_text(encoding="utf-8")

# ======================================
# MAIN UI
# ======================================

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 HTML Preview")
    st.text_area("HTML Content", html_text, height=400)

with col2:
    st.subheader("🧾 JSON Target Input")
    json_text = st.text_area(
        "Paste expected JSON output here",
        height=400,
        placeholder='{\n  "name": "MIT",\n  "apply_url": "/apply"\n}'
    )

# ======================================
# ACTION
# ======================================

if st.button("🚀 Generate Python Extractor"):
    try:
        target_json = json.loads(json_text)
    except Exception as e:
        st.error(f"Invalid JSON: {e}")
        st.stop()

    soup = BeautifulSoup(html_text, "lxml")

    with st.spinner("Learning DOM selectors..."):
        schema = learn_schema(target_json, soup)

    if not schema:
        st.error("No matching fields found in HTML.")
        st.stop()

    st.success("Schema learned successfully!")

    # Show schema
    st.subheader("✅ Learned Selectors")
    st.json(schema)

    # Generate code
    code = generate_extractor(schema)

    st.subheader("🐍 Generated Python Code")
    st.code(code, language="python")

    # Save file
    output_path = GENERATED_DIR / "extractor.py"
    output_path.write_text(code, encoding="utf-8")

    st.download_button(
        "⬇️ Download extractor.py",
        data=code,
        file_name="extractor.py",
        mime="text/plain"
    )
```

## 📁 `extractors/extractor_bigfuture.py`

```python
import json
from bs4 import BeautifulSoup
from typing import Any, Dict, List
from datetime import datetime


# =========================================================
# Safe navigation helpers
# =========================================================

def deep_get(obj: Dict, path: List[str], default=None):
    cur = obj
    for key in path:
        if not isinstance(cur, dict):
            return default
        cur = cur.get(key)
        if cur is None:
            return default
    return cur


def coalesce(obj: Dict, paths: List[List[str]], default=None):
    """
    Try multiple candidate paths and return first non-null value.
    """
    for path in paths:
        value = deep_get(obj, path)
        if value not in (None, "", []):
            return value
    return default


def to_int(value):
    try:
        if value is None:
            return None
        return int(value)
    except Exception:
        return None


# =========================================================
# Main extractor
# =========================================================

def extract(html: str) -> dict:
    soup = BeautifulSoup(html, "lxml")

    output = {
        "source": "bigfuture",
        "schema_version": "2.0",
        "collegeData": {
            "orgId": None,
            "name": None,
            "city": None,
            "state": None,
            "zipCode": None,
            "schoolSetting": None,
            "schoolSize": None,

            "admissions_metrics": {},
            "financials": {},
            "collegeMajors": [],
            "apExamTypes": [],
            "studentBody": {},
            "studentSports": [],
            "similarCollegesList": []
        },
        "_meta": {
            "missing_fields": [],
            "extracted_at": datetime.utcnow().isoformat(timespec="seconds")
        }
    }

    # -----------------------------------------------------
    # Extract Next.js payload
    # -----------------------------------------------------

    next_el = soup.select_one("script#__NEXT_DATA__")
    if not next_el or not next_el.string:
        output["_meta"]["error"] = "Missing __NEXT_DATA__ payload"
        return output

    try:
        payload = json.loads(next_el.string)
    except Exception as e:
        output["_meta"]["error"] = f"Invalid JSON payload: {e}"
        return output

    props = payload.get("props", {}).get("pageProps", {})
    college_data = coalesce(props, [
        ["collegeData"],
        ["college"],
        ["profile"]
    ], default={})

    if not college_data:
        output["_meta"]["error"] = "collegeData not found in payload"
        return output

    # -----------------------------------------------------
    # Core identity fields
    # -----------------------------------------------------

    cd = output["collegeData"]

    cd["orgId"] = coalesce(college_data, [["orgId"], ["id"]])
    cd["name"] = coalesce(college_data, [["name"]])
    cd["city"] = coalesce(college_data, [["city"], ["location", "city"]])
    cd["state"] = coalesce(college_data, [["state"], ["location", "state"]])
    cd["zipCode"] = coalesce(college_data, [["zipCode"], ["postalCode"]])
    cd["schoolSetting"] = coalesce(college_data, [["schoolSetting"], ["setting"]])
    cd["schoolSize"] = coalesce(college_data, [["schoolSize"], ["size"]])

    # -----------------------------------------------------
    # Admissions metrics
    # -----------------------------------------------------

    admissions = {}

    admissions["acceptanceRate"] = to_int(
        coalesce(college_data, [["acceptanceRate"], ["admissions", "acceptanceRate"]])
    )

    admissions["totalApplicants"] = to_int(
        coalesce(college_data, [["totalApplicants"], ["admissions", "totalApplicants"]])
    )

    admissions["rsatMathScore25thPercentile"] = to_int(
        coalesce(college_data, [["rsatMathScore25thPercentile"]])
    )

    admissions["rsatMathScore75thPercentile"] = to_int(
        coalesce(college_data, [["rsatMathScore75thPercentile"]])
    )

    admissions["actCompositeScore25thPercentile"] = to_int(
        coalesce(college_data, [["actCompositeScore25thPercentile"]])
    )

    admissions["actCompositeScore75thPercentile"] = to_int(
        coalesce(college_data, [["actCompositeScore75thPercentile"]])
    )

    cd["admissions_metrics"] = admissions

    # -----------------------------------------------------
    # Financials
    # -----------------------------------------------------

    financials = {}

    financials["inStateTuition"] = to_int(
        coalesce(college_data, [["inStateTuition"], ["tuition", "inState"]])
    )

    financials["outOfStateTuition"] = to_int(
        coalesce(college_data, [["outOfStateTuition"], ["tuition", "outOfState"]])
    )

    financials["averageAidAwarded"] = to_int(
        coalesce(college_data, [["averageAidAwarded"], ["financialAid", "averageAward"]])
    )

    financials["graduationDebt"] = to_int(
        coalesce(college_data, [["graduationDebt"]])
    )

    financials["averageHousingCost"] = to_int(
        coalesce(college_data, [["averageHousingCost"], ["housing", "averageCost"]])
    )

    cd["financials"] = financials

    # -----------------------------------------------------
    # College majors
    # -----------------------------------------------------

    majors = coalesce(college_data, [["collegeMajors"]], default=[])
    if isinstance(majors, list):
        for m in majors:
            cd["collegeMajors"].append({
                "name": m.get("name"),
                "cipCode": m.get("cipCode"),
                "cipDefinition": m.get("cipDefinition")
            })

    # -----------------------------------------------------
    # AP exam types
    # -----------------------------------------------------

    ap_types = coalesce(college_data, [["apExamTypes"]], default=[])
    if isinstance(ap_types, list):
        for exam in ap_types:
            cd["apExamTypes"].append({
                "examType": exam.get("examType"),
                "values": exam.get("values", [])
            })

    # -----------------------------------------------------
    # Student body
    # -----------------------------------------------------

    student_body = {}

    student_body["totalUndergraduates"] = to_int(
        coalesce(college_data, [["studentBody", "totalUndergraduates"]])
    )

    student_body["hispanicPercent"] = to_int(
        coalesce(college_data, [["studentBody", "hispanicPercent"]])
    )

    student_body["whitePercent"] = to_int(
        coalesce(college_data, [["studentBody", "whitePercent"]])
    )

    student_body["asianPercent"] = to_int(
        coalesce(college_data, [["studentBody", "asianPercent"]])
    )

    cd["studentBody"] = student_body

    # -----------------------------------------------------
    # Student sports
    # -----------------------------------------------------

    sports = coalesce(college_data, [["studentSports"]], default=[])
    if isinstance(sports, list):
        for s in sports:
            cd["studentSports"].append({
                "sportDescription": s.get("sportDescription"),
                "genderDescription": s.get("genderDescription"),
                "sportTypeDescription": s.get("sportTypeDescription")
            })

    # -----------------------------------------------------
    # Similar colleges
    # -----------------------------------------------------

    similar = coalesce(college_data, [["similarCollegesList"]], default=[])
    if isinstance(similar, list):
        cd["similarCollegesList"] = similar

    # -----------------------------------------------------
    # Missing field diagnostics
    # -----------------------------------------------------

    def scan_missing(prefix, obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                scan_missing(f"{prefix}.{k}", v)
        else:
            if obj is None:
                output["_meta"]["missing_fields"].append(prefix)

    scan_missing("collegeData", cd)

    return output


# import json
# from bs4 import BeautifulSoup
# from typing import Any, Dict, List


# # =========================================================
# # Safe JSON navigation helpers
# # =========================================================

# def deep_get(obj: Dict, path: List[str], default=None):
#     """
#     Safely navigate nested dictionaries.
#     Example:
#         deep_get(data, ["props", "pageProps", "college", "name"])
#     """
#     cur = obj
#     for key in path:
#         if not isinstance(cur, dict):
#             return default
#         cur = cur.get(key)
#         if cur is None:
#             return default
#     return cur


# def first_existing(obj: Dict, paths: List[List[str]], default=None):
#     """
#     Try multiple paths and return the first non-null value.
#     """
#     for path in paths:
#         value = deep_get(obj, path)
#         if value not in (None, "", []):
#             return value
#     return default


# # =========================================================
# # Main extractor
# # =========================================================

# def extract(html: str) -> dict:
#     soup = BeautifulSoup(html, "lxml")

#     result = {
#         "source": "bigfuture",
#         "title": None,

#         # normalized fields
#         "college": {
#             "name": None,
#             "city": None,
#             "state": None
#         },
#         "admissions": {
#             "acceptance_rate": None,
#             "deadline": None,
#             "application_fee": None
#         },
#         "scores": {
#             "sat_range": None,
#             "act_range": None
#         },

#         # diagnostics
#         "_meta": {
#             "missing_fields": [],
#             "schema_version": "1.1"
#         }
#     }

#     # -------------------------
#     # Title
#     # -------------------------
#     title_el = soup.select_one("title")
#     result["title"] = title_el.get_text(strip=True) if title_el else None

#     # -------------------------
#     # Extract Next.js payload
#     # -------------------------
#     next_el = soup.select_one("script#__NEXT_DATA__")
#     if not next_el or not next_el.string:
#         result["_meta"]["error"] = "Missing __NEXT_DATA__ block"
#         return result

#     try:
#         payload = json.loads(next_el.string)
#     except Exception as e:
#         result["_meta"]["error"] = f"Invalid JSON payload: {e}"
#         return result

#     # -------------------------
#     # Root object
#     # -------------------------
#     props = payload.get("props", {}).get("pageProps", {})

#     # -------------------------
#     # College fields (multi-path fallback)
#     # -------------------------
#     result["college"]["name"] = first_existing(props, [
#         ["college", "name"],
#         ["collegeData", "name"],
#         ["profile", "name"]
#     ])

#     result["college"]["city"] = first_existing(props, [
#         ["college", "city"],
#         ["collegeData", "city"],
#         ["profile", "location", "city"]
#     ])

#     result["college"]["state"] = first_existing(props, [
#         ["college", "state"],
#         ["collegeData", "state"],
#         ["profile", "location", "state"]
#     ])

#     # -------------------------
#     # Admissions fields
#     # -------------------------
#     result["admissions"]["acceptance_rate"] = first_existing(props, [
#         ["admissions", "acceptanceRate"],
#         ["collegeData", "acceptanceRate"],
#         ["profile", "admissions", "acceptanceRate"]
#     ])

#     result["admissions"]["deadline"] = first_existing(props, [
#         ["admissions", "regularDecisionDeadline"],
#         ["collegeData", "deadlines", "regular"],
#         ["profile", "deadlines", "regular"]
#     ])

#     result["admissions"]["application_fee"] = first_existing(props, [
#         ["admissions", "applicationFee"],
#         ["collegeData", "applicationFee"]
#     ])

#     # -------------------------
#     # Test score fields
#     # -------------------------
#     result["scores"]["sat_range"] = first_existing(props, [
#         ["scores", "sat", "range"],
#         ["collegeData", "sat", "range"]
#     ])

#     result["scores"]["act_range"] = first_existing(props, [
#         ["scores", "act", "range"],
#         ["collegeData", "act", "range"]
#     ])

#     # -------------------------
#     # Diagnostics: missing fields
#     # -------------------------
#     for group, fields in [
#         ("college", result["college"]),
#         ("admissions", result["admissions"]),
#         ("scores", result["scores"]),
#     ]:
#         for field, value in fields.items():
#             if value is None:
#                 result["_meta"]["missing_fields"].append(f"{group}.{field}")

#     return result


# import json
# from bs4 import BeautifulSoup


# def extract(html: str) -> dict:
#     soup = BeautifulSoup(html, "lxml")

#     result = {
#         "source": "bigfuture",
#         "title": None,
#         "college": {},
#         "admissions": {},
#         "scores": {}
#     }

#     # -------------------------
#     # Title
#     # -------------------------
#     title_el = soup.select_one("title")
#     result["title"] = title_el.get_text(strip=True) if title_el else None

#     # -------------------------
#     # Next.js payload
#     # -------------------------
#     next_el = soup.select_one("script#__NEXT_DATA__")
#     if not next_el:
#         result["error"] = "No __NEXT_DATA__ found"
#         return result

#     try:
#         payload = json.loads(next_el.string)
#     except Exception as e:
#         result["error"] = f"Failed to parse __NEXT_DATA__: {e}"
#         return result

#     # -------------------------
#     # Safe navigation
#     # -------------------------
#     try:
#         props = payload.get("props", {}).get("pageProps", {})

#         college = props.get("college", {})
#         admissions = props.get("admissions", {})
#         scores = props.get("scores", {})

#         result["college"] = {
#             "name": college.get("name"),
#             "city": college.get("city"),
#             "state": college.get("state"),
#         }

#         result["admissions"] = {
#             "acceptance_rate": admissions.get("acceptanceRate"),
#             "deadline": admissions.get("regularDecisionDeadline"),
#             "application_fee": admissions.get("applicationFee"),
#         }

#         result["scores"] = {
#             "sat": scores.get("sat", {}).get("range"),
#             "act": scores.get("act", {}).get("range"),
#         }

#     except Exception as e:
#         result["error"] = f"Schema navigation error: {e}"

#     return result

# import streamlit as st
# from pathlib import Path
# import json
# import time
# from datetime import datetime
# import importlib

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="Bulk HTML → JSON Converter",
#     layout="wide"
# )

# st.title("📦 Bulk HTML → JSON Converter")
# st.caption("Batch convert HTML files into JSON with provenance tracking.")

# # =========================================================
# # PATHS
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parent.parent
# DATA_DIR = BASE_DIR / "data"
# HTML_DIRS = [
#     BASE_DIR / "html_samples",
#     BASE_DIR / "html_samples_v1",
# ]
# OUTPUT_DIR = BASE_DIR / "json_outputs"
# REGISTRY_PATH = DATA_DIR / "registry.json"

# OUTPUT_DIR.mkdir(exist_ok=True)
# DATA_DIR.mkdir(exist_ok=True)

# # =========================================================
# # EXTRACTOR LOADER
# # =========================================================

# def load_extractor(module_path: str):
#     module = importlib.import_module(module_path)
#     return module.extract


# EXTRACTOR_PATH = "extractors.extractor_bigfuture"
# extract = load_extractor(EXTRACTOR_PATH)

# # =========================================================
# # HELPERS
# # =========================================================

# def discover_html_files():
#     files = []
#     for folder in HTML_DIRS:
#         if folder.exists():
#             for f in folder.glob("*.html"):
#                 files.append(f)
#     return sorted(files)


# def save_json(name: str, data: dict):
#     path = OUTPUT_DIR / name
#     with open(path, "w", encoding="utf-8") as f:
#         json.dump(data, f, indent=2, ensure_ascii=False)
#     return path


# def update_registry(entries):
#     registry = {
#         "version": "1.0",
#         "generated_at": datetime.now().isoformat(timespec="seconds"),
#         "entries": entries
#     }

#     with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
#         json.dump(registry, f, indent=2, ensure_ascii=False)


# # =========================================================
# # SIDEBAR
# # =========================================================

# st.sidebar.header("📂 HTML Sources")

# html_files = discover_html_files()

# selected_files = st.sidebar.multiselect(
#     "Select HTML files",
#     html_files,
#     default=html_files,
#     format_func=lambda p: f"{p.parent.name}/{p.name}"
# )

# # =========================================================
# # MAIN
# # =========================================================

# run = st.button("🚀 Run Bulk Extraction")

# if run:

#     if not selected_files:
#         st.warning("No files selected.")
#         st.stop()

#     progress = st.progress(0)
#     status_table = []
#     preview_data = {}
#     registry_entries = []

#     total = len(selected_files)

#     for idx, path in enumerate(selected_files, start=1):

#         filename = path.name
#         html = path.read_text(encoding="utf-8")

#         try:
#             data = extract(html)
#             json_name = path.stem + ".json"
#             output_path = save_json(json_name, data)

#             status = "success"
#             error = ""

#             preview_data[json_name] = data

#         except Exception as e:
#             status = "failed"
#             error = str(e)

#         registry_entries.append({
#             "id": path.stem,
#             "html_source": f"{path.parent.name}/{path.name}",
#             "json_output": f"{OUTPUT_DIR.name}/{path.stem}.json",
#             "extractor": EXTRACTOR_PATH,
#             "status": status
#         })

#         status_table.append({
#             "file": filename,
#             "status": status,
#             "error": error
#         })

#         progress.progress(idx / total)
#         time.sleep(0.05)

#     # -------------------------
#     # Save registry
#     # -------------------------
#     update_registry(registry_entries)

#     # -------------------------
#     # UI
#     # -------------------------
#     st.success(f"🎉 Processed {total} files successfully.")

#     st.subheader("📊 Batch Status")
#     st.dataframe(status_table, use_container_width=True)

#     st.subheader("🧾 JSON Preview")
#     selected_preview = st.selectbox(
#         "Select JSON file",
#         list(preview_data.keys())
#     )

#     if selected_preview:
#         st.json(preview_data[selected_preview])

#     st.info(f"📘 Registry updated: {REGISTRY_PATH}")


# import json
# from bs4 import BeautifulSoup


# def extract(html: str) -> dict:
#     soup = BeautifulSoup(html, "lxml")

#     result = {
#         "source": "bigfuture",
#         "title": None,
#         "college": {},
#         "admissions": {},
#         "scores": {}
#     }

#     # -------------------------
#     # Title
#     # -------------------------
#     title_el = soup.select_one("title")
#     result["title"] = title_el.get_text(strip=True) if title_el else None

#     # -------------------------
#     # Next.js payload
#     # -------------------------
#     next_el = soup.select_one("script#__NEXT_DATA__")
#     if not next_el:
#         result["error"] = "No __NEXT_DATA__ found"
#         return result

#     try:
#         payload = json.loads(next_el.string)
#     except Exception as e:
#         result["error"] = f"Failed to parse __NEXT_DATA__: {e}"
#         return result

#     # -------------------------
#     # Safe navigation
#     # -------------------------
#     try:
#         props = payload.get("props", {}).get("pageProps", {})

#         college = props.get("college", {})
#         admissions = props.get("admissions", {})
#         scores = props.get("scores", {})

#         result["college"] = {
#             "name": college.get("name"),
#             "city": college.get("city"),
#             "state": college.get("state"),
#         }

#         result["admissions"] = {
#             "acceptance_rate": admissions.get("acceptanceRate"),
#             "deadline": admissions.get("regularDecisionDeadline"),
#             "application_fee": admissions.get("applicationFee"),
#         }

#         result["scores"] = {
#             "sat": scores.get("sat", {}).get("range"),
#             "act": scores.get("act", {}).get("range"),
#         }

#     except Exception as e:
#         result["error"] = f"Schema navigation error: {e}"

#     return result


# import json
# from bs4 import BeautifulSoup


# def extract(html: str) -> dict:
#     soup = BeautifulSoup(html, "lxml")

#     result = {
#         "title": None,
#         "college": {},
#         "admissions": {},
#         "scores": {},
#         "raw_next_data": None
#     }

#     # -------------------------
#     # Page title
#     # -------------------------
#     title_el = soup.select_one("title")
#     result["title"] = title_el.get_text(strip=True) if title_el else None

#     # -------------------------
#     # Extract Next.js JSON
#     # -------------------------
#     next_el = soup.select_one("script#__NEXT_DATA__")
#     if not next_el:
#         result["error"] = "No __NEXT_DATA__ found"
#         return result

#     try:
#         next_json = json.loads(next_el.string)
#         result["raw_next_data"] = next_json  # optional (can disable later)
#     except Exception as e:
#         result["error"] = f"Failed to parse __NEXT_DATA__: {e}"
#         return result

#     # -------------------------
#     # Navigate BigFuture payload
#     # -------------------------
#     try:
#         props = next_json["props"]["pageProps"]

#         college = props.get("college", {})
#         admissions = props.get("admissions", {})
#         scores = props.get("scores", {})

#         # College info
#         result["college"] = {
#             "name": college.get("name"),
#             "city": college.get("city"),
#             "state": college.get("state"),
#             "acceptance_rate": admissions.get("acceptanceRate"),
#             "application_deadline": admissions.get("regularDecisionDeadline"),
#         }

#         # Test scores
#         result["scores"] = {
#             "sat_range": scores.get("sat", {}).get("range"),
#             "act_range": scores.get("act", {}).get("range"),
#         }

#         # Raw admissions block (optional)
#         result["admissions"] = admissions

#     except Exception as e:
#         result["error"] = f"Failed to navigate BigFuture schema: {e}"

#     return result


# from bs4 import BeautifulSoup

# def extract(html):
#     soup = BeautifulSoup(html, 'lxml')
#     data = {}

#     el = soup.select_one('html:nth-of-type(1)')
#     if el:
#         data['title'] = el.get_text(strip=True)
#     else:
#         data['title'] = None

#     el = soup.select_one('style#onetrust-style')
#     if el:
#         data['sections[].heading'] = el.get_text(strip=True)
#     else:
#         data['sections[].heading'] = None

#     el = soup.select_one('html:nth-of-type(1)')
#     if el:
#         data['sections[].paragraphs[]'] = el.get_text(strip=True)
#     else:
#         data['sections[].paragraphs[]'] = None

#     el = soup.select_one('script#__NEXT_DATA__')
#     if el:
#         data['sections[].lists'] = el.get_text(strip=True)
#     else:
#         data['sections[].lists'] = None

#     el = soup.select_one('script#__NEXT_DATA__')
#     if el:
#         data['sections[].tables'] = el.get_text(strip=True)
#     else:
#         data['sections[].tables'] = None

#     el = soup.select_one('script#__NEXT_DATA__')
#     if el:
#         data['sections[].links'] = el.get_text(strip=True)
#     else:
#         data['sections[].links'] = None

#     return data
```

## 📁 `generated/extractor.py`

```python
from bs4 import BeautifulSoup

def extract(html):
    soup = BeautifulSoup(html, 'lxml')
    data = {}

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['title'] = el.get_text(strip=True)
    else:
        data['title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['college.name'] = el.get_text(strip=True)
    else:
        data['college.name'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['college.city'] = el.get_text(strip=True)
    else:
        data['college.city'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['college.state'] = el.get_text(strip=True)
    else:
        data['college.state'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['college.acceptance_rate'] = el.get_text(strip=True)
    else:
        data['college.acceptance_rate'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['college.application_deadline'] = el.get_text(strip=True)
    else:
        data['college.application_deadline'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['scores.sat_range'] = el.get_text(strip=True)
    else:
        data['scores.sat_range'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['scores.act_range'] = el.get_text(strip=True)
    else:
        data['scores.act_range'] = None

    el = soup.select_one('div#csp-banner-section > div.sc-17318811-1.jaFblF > div.sc-b6ab8e35-0.lnAMrT > div.college-logo-image-wrapper > img.college-logo-image')
    if el:
        data['raw_next_data.props.pageProps.collegeData.orgId'] = el.get('src')
    else:
        data['raw_next_data.props.pageProps.collegeData.orgId'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.name'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.name'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.city'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.city'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.state'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.state'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.stateName'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.stateName'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.country'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.country'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.zipCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.zipCode'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.countryName'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.countryName'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.schoolSetting'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.schoolSetting'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.schoolTypeByDesignation'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.schoolTypeByDesignation'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.schoolTypeByYears'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.schoolTypeByYears'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.schoolSize'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.schoolSize'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.averageNetPrice'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.averageNetPrice'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.graduationRate'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.graduationRate'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.satOrAct'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.satOrAct'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.directAdmission'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.directAdmission'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.commonApplicationUrl'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.commonApplicationUrl'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.rsatMathScore25thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.rsatMathScore25thPercentile'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.rsatMathScore75thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.rsatMathScore75thPercentile'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.rsatEbrwScore25thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.rsatEbrwScore25thPercentile'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.rsatEbrwScore75thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.rsatEbrwScore75thPercentile'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.satCompositeScore25thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.satCompositeScore25thPercentile'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.satCompositeScore75thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.satCompositeScore75thPercentile'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.actCompositeScore25thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.actCompositeScore25thPercentile'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.actCompositeScore75thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.actCompositeScore75thPercentile'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolHistoricallyBlackInd'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolHistoricallyBlackInd'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolTribalCollegeInd'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolTribalCollegeInd'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolHispanicServingInd'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolHispanicServingInd'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolMensCollegeInd'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolMensCollegeInd'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolWomensCollegeInd'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.specializedSchoolWomensCollegeInd'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.religiousAffiliation'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.religiousAffiliation'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.acceptanceRate'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.acceptanceRate'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.financialNeedMet'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.financialNeedMet'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.contactPhone'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.contactPhone'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.contactPhoneFormatted'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.contactPhoneFormatted'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.contactPhoneUri'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.contactPhoneUri'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apPlacementAwarded'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apPlacementAwarded'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apCreditAwarded'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apCreditAwarded'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apInstPolicyUrl'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apInstPolicyUrl'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apInstPolicyDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apInstPolicyDescription'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].code'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].code'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpPlacementOnly'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpPlacementOnly'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpMinScoreRequired'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpMinScoreRequired'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpCreditsAwarded'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpCreditsAwarded'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpCourseEquivalent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpCourseEquivalent'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpSchoolMajor'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpSchoolMajor'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpCreditUsedFor'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].values[].apcpCreditUsedFor'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].examType'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.apExamTypes[].examType'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.pin.lon'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.pin.lon'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.pin.lat'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.pin.lat'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.description'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.vocationalSchool'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.vocationalSchool'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.vanityUri'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.collegeData.vanityUri'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.redirectUris'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.redirectUris'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.lat'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.lat'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.lon'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.lon'] = None

    el = soup.select_one('div#main-content > div.container.cb-padding-top-48 > div.row > div.col-lg-5.offset-lg-2 > div.sc-87c6ded5-0.falVSk > div.csp-important-dates-section-description > a:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.schoolUrl'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.collegeData.schoolUrl'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.virtualTourVideoUrl'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.virtualTourVideoUrl'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.countryCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.countryCode'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.nationalDialingCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.nationalDialingCode'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.localNumber'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.localNumber'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.streetAddress'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.streetAddress'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.earlyActionDate'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.earlyActionDate'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.earlyDecision'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.earlyDecision'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.earlyDecisionDate'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.earlyDecisionDate'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.regularDecisionDate'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.regularDecisionDate'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.financialAidApplicationPriorityDeadline'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.financialAidApplicationPriorityDeadline'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.financialAidApplicationRegularDeadline'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.financialAidApplicationRegularDeadline'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.feeWaiverCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.feeWaiverCode'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.feeWaiverIndicator'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.feeWaiverIndicator'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.diCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.diCode'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.applicationSiteUrl'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.applicationSiteUrl'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.netPriceCalculatorUrl'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.netPriceCalculatorUrl'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.commuterOrResidential'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.commuterOrResidential'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(13)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.locationCode'] = el.get('src')
    else:
        data['raw_next_data.props.pageProps.collegeData.locationCode'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.degreesOffered[].degreeCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.degreesOffered[].degreeCode'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.degreesOffered[].degreeDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.degreesOffered[].degreeDescription'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.genderCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.genderCode'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.institutionTypes[].institutionTypeDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.institutionTypes[].institutionTypeDescription'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(14)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.institutionTypes[].institutionTypeCode'] = el.get('src')
    else:
        data['raw_next_data.props.pageProps.collegeData.institutionTypes[].institutionTypeCode'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.totalApplicants'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.totalApplicants'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.admittedApplicants'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.admittedApplicants'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.enrolledApplicants'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.enrolledApplicants'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentsReceivingAidPercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentsReceivingAidPercent'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(9)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.freshmenWithNeedAidPercent'] = el.get('src')
    else:
        data['raw_next_data.props.pageProps.collegeData.freshmenWithNeedAidPercent'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.financialAidMetPercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.financialAidMetPercent'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.averageAidAwarded'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.averageAidAwarded'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.needBasedAward'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.needBasedAward'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.needBasedLoanAmount'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.needBasedLoanAmount'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.nonNeedBasedAid'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.nonNeedBasedAid'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.graduationDebt'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.graduationDebt'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.notificationDate'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.notificationDate'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.responseDeadline'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.responseDeadline'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.averageNetPriceBelow30K'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.averageNetPriceBelow30K'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.averageNetPrice30To48K'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.averageNetPrice30To48K'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.averageNetPrice48To75K'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.averageNetPrice48To75K'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.averageNetPrice75To110K'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.averageNetPrice75To110K'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.averageNetPriceAbove110K'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.averageNetPriceAbove110K'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.inStateTuition'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.inStateTuition'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.outOfStateTuition'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.outOfStateTuition'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.privateTuition'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.privateTuition'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.averageHousingCost'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.averageHousingCost'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.booksAndSuppliesCost'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.booksAndSuppliesCost'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.estimatedPersonalExpenses'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.estimatedPersonalExpenses'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.transportationCosts'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.transportationCosts'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.financialAidOfficePhoneNumber'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.financialAidOfficePhoneNumber'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.graduationRatePercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.graduationRatePercent'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(9)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.sophomoreYearReturnPercent'] = el.get('src')
    else:
        data['raw_next_data.props.pageProps.collegeData.sophomoreYearReturnPercent'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentFacultyRatio'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentFacultyRatio'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].code'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].code'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].cipCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].cipCode'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].name'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].name'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].cipDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].cipDescription'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].cipDefinition'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.collegeMajors[].cipDefinition'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].code'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].code'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].cipCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].cipCode'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].name'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].name'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].cipDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].cipDescription'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].cipDefinition'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.cipMajors[].cipDefinition'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studyOptions[].studyOptionDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studyOptions[].studyOptionDescription'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studyOptions[].studyOptionCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studyOptions[].studyOptionCode'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.gpa400'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.gpa400'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.gpa375To399'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.gpa375To399'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.gpa350To374'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.gpa350To374'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.gpa325To349'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.gpa325To349'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.gpa300To324'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.gpa300To324'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.gpa250To299'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.gpa250To299'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.gpa200To249'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.gpa200To249'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.gpa100To199'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.gpa100To199'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.gpaBelow100'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.gpaBelow100'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.highSchoolGpa'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.highSchoolGpa'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.highSchoolRank'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.highSchoolRank'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.prepCourses'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.prepCourses'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.recommendations'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.recommendations'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.applicationFeeAmount'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.applicationFeeAmount'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].genderDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].genderDescription'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].sportCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].sportCode'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].genderCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].genderCode'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].sportTypeDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].sportTypeDescription'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].sportTypeCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].sportTypeCode'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].sportDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentSports[].sportDescription'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(28)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.totalUndergraduates'] = el.get('src')
    else:
        data['raw_next_data.props.pageProps.collegeData.totalUndergraduates'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.totalGraduates'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.totalGraduates'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.fullTimeEnrolled'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.fullTimeEnrolled'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.partTimeEnrolled'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.partTimeEnrolled'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.africanAmericanPercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.africanAmericanPercent'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(17)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.asianPercent'] = el.get('src')
    else:
        data['raw_next_data.props.pageProps.collegeData.asianPercent'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.hispanicPercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.hispanicPercent'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.multiracialPercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.multiracialPercent'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.nativeAmericanPercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.nativeAmericanPercent'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.pacificIslanderPercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.pacificIslanderPercent'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.unknownPercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.unknownPercent'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.whitePercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.whitePercent'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(13)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.internationalPercent'] = el.get('src')
    else:
        data['raw_next_data.props.pageProps.collegeData.internationalPercent'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.outOfStatePercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.outOfStatePercent'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentActivities[].higherEducationActivityDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentActivities[].higherEducationActivityDescription'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentActivities[].onCampusHousingIndicator'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentActivities[].onCampusHousingIndicator'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.studentActivities[].higherEducationActivityCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.studentActivities[].higherEducationActivityCode'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.firstYearCollegeHousingPercent'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.firstYearCollegeHousingPercent'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.averageHousingCostForCampusLife'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.averageHousingCostForCampusLife'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.housingOptions[].housingOptionCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.housingOptions[].housingOptionCode'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.housingOptions[].housingOptionDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.housingOptions[].housingOptionDescription'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.needBasedFinAidForIntlStudentsInd'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.needBasedFinAidForIntlStudentsInd'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.collegeData.nonNeedBasedFinAidForIntlStudentsInd'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.nonNeedBasedFinAidForIntlStudentsInd'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.collegeData.applicationsAccepted[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.applicationsAccepted[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.ipedsId'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.ipedsId'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.youtube[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.youtube[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.twitter[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.twitter[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.other[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.other[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.facebook[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.facebook[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.instagram[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.instagram[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.linkedin'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.collegeData.socialMedia.linkedin'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].orgId'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].orgId'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].name'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].name'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].city'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].city'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].state'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].state'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].zipCode'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].zipCode'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].stateName'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].stateName'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].country'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].country'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(2)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].countryName'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].countryName'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].schoolSetting'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].schoolSetting'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].schoolTypeByDesignation'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].schoolTypeByDesignation'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].schoolTypeByYears'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].schoolTypeByYears'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].schoolSize'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].schoolSize'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].averageNetPrice'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].averageNetPrice'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].graduationRate'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].graduationRate'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].directAdmission'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].directAdmission'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].commonApplicationUrl'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].commonApplicationUrl'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].satOrAct'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].satOrAct'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].rmsFitness'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].rmsFitness'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].rsatMathScore25thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].rsatMathScore25thPercentile'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].rsatMathScore75thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].rsatMathScore75thPercentile'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].rsatEbrwScore25thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].rsatEbrwScore25thPercentile'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].rsatEbrwScore75thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].rsatEbrwScore75thPercentile'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].satCompositeScore25thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].satCompositeScore25thPercentile'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].satCompositeScore75thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].satCompositeScore75thPercentile'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].actCompositeScore25thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].actCompositeScore25thPercentile'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].actCompositeScore75thPercentile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].actCompositeScore75thPercentile'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].apPlacementAwarded'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].apPlacementAwarded'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].apCreditAwarded'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].apCreditAwarded'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].apInstPolicyUrl'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].apInstPolicyUrl'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].apInstPolicyDescription'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].apInstPolicyDescription'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].vocationalSchool'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].vocationalSchool'] = None

    el = soup.select_one('div#main-content > div.container > div.row.cb-no-gutter > div.col-lg-8.offset-lg-2 > section.sc-32c54a86-0.fUgfNN > div.sc-32c54a86-1.bmKUUN > div.cb-horizontal-carousel > div.cb-horizontal-carousel-nav > div.cb-horizontal-carousel-content > ul.sc-c643dbff-1.jovJgf > li.sc-fa3c99df-0.gdUdHT > div.cb-card-content > a:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].vanityUri'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].vanityUri'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].redirectUris'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].redirectUris'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.youtube'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.youtube'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.twitter[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.twitter[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.other'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.other'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.facebook[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.facebook[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.instagram[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.instagram[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.linkedin[]'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.similarCollegesList[].socialMedia.linkedin[]'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.importantDatesContent.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.importantDatesContent.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.moreAboutCollegesContent.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.moreAboutCollegesContent.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.moreAboutCollegesContent.paragraph7Both'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.moreAboutCollegesContent.paragraph7Both'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.moreAboutCollegesContent.paragraph7GradRate'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.moreAboutCollegesContent.paragraph7GradRate'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.moreAboutCollegesContent.paragraph7AcceptRate'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.moreAboutCollegesContent.paragraph7AcceptRate'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.academicsData.sectionHeader.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsData.sectionHeader.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.academicsData.sectionHeader.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.academicsData.sectionHeader.description'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.academicsData.graduationRate.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsData.graduationRate.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.academicsData.graduationRate.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.academicsData.graduationRate.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsData.graduationRate.class'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsData.graduationRate.class'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsData.majorsAvailable.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsData.majorsAvailable.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.academicsData.majorsAvailable.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.academicsData.majorsAvailable.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsData.majorsAvailable.class'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsData.majorsAvailable.class'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsData.studentFacultyRatio.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsData.studentFacultyRatio.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.academicsData.studentFacultyRatio.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.academicsData.studentFacultyRatio.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsData.studentFacultyRatio.class'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsData.studentFacultyRatio.class'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsData.returningForSophomore.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsData.returningForSophomore.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.academicsData.returningForSophomore.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.academicsData.returningForSophomore.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsData.returningForSophomore.class'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsData.returningForSophomore.class'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsSummaryData.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsSummaryData.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line1'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line1'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line2'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line2'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line3'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line3'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line4'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line4'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line5'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.academicsSummaryData.description.line5'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.sectionHeaderTitle'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.sectionHeaderTitle'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.majors.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.majors.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.majors.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.majors.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.sectionHeader.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.sectionHeader.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.sectionHeader.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.sectionHeader.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.exploreCareerPath.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.exploreCareerPath.title'] = None

    el = soup.select_one('li#bf-detailed-profiles-local-navigation-option-0-item-0 > a:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.exploreCareerPath.url'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.exploreCareerPath.url'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.readMoreAboutMajors.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.readMoreAboutMajors.title'] = None

    el = soup.select_one('li#bf-detailed-profiles-local-navigation-option-1-item-8 > a:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.readMoreAboutMajors.url'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.moreAboutMajors.readMoreAboutMajors.url'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.studyOptionsData.studyOptions.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.studyOptionsData.studyOptions.title'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsSummaryData.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsSummaryData.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line1'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line1'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line2'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line2'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line3'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line3'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line4'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line4'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line5'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line5'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line6'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsSummaryData.description.line6'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.sectionHeader.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.sectionHeader.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.sectionHeader.descriptionNoLink'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.sectionHeader.descriptionNoLink'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.applicationDue.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.applicationDue.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.applicationDue.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.applicationDue.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.priorityApplicationDue.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.priorityApplicationDue.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.priorityApplicationDue.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.priorityApplicationDue.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.notificationDate.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.notificationDate.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.notificationDate.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.notificationDate.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.responseDeadline.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.responseDeadline.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.responseDeadline.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAidDates.responseDeadline.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.sectionHeader.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.sectionHeader.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.sectionHeader.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.sectionHeader.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.sectionTitle'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.sectionTitle'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.studentsWithFinancialAidCMS.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.studentsWithFinancialAidCMS.title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.studentsWithFinancialAidCMS.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.studentsWithFinancialAidCMS.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.freshmenNeedCMS.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.freshmenNeedCMS.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.freshmenNeedCMS.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.freshmenNeedCMS.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.prcntNeedMetCMS.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.prcntNeedMetCMS.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.prcntNeedMetCMS.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.distribution.contents.prcntNeedMetCMS.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.sectionTitle'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.sectionTitle'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.avgAwardedCMS.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.avgAwardedCMS.title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.avgAwardedCMS.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.avgAwardedCMS.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.needBasedAwardCMS.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.needBasedAwardCMS.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.needBasedAwardCMS.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.needBasedAwardCMS.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.needBasedLoanCMS.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.needBasedLoanCMS.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.needBasedLoanCMS.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.needBasedLoanCMS.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.nonNeedBasedAidCMS.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.nonNeedBasedAidCMS.title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.nonNeedBasedAidCMS.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.nonNeedBasedAidCMS.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.graduationDebtCMS.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.graduationDebtCMS.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.graduationDebtCMS.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.avgPackageDetails.contents.graduationDebtCMS.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.guaranteePlans.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.guaranteePlans.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.guaranteePlans.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.guaranteePlans.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsFinancialAid.paymentOptions.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsFinancialAid.paymentOptions.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(12)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.sectionHeader.title'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.sectionHeader.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.sectionHeader.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.sectionHeader.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.netPrice.sectionTitle'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.netPrice.sectionTitle'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.netPrice.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.netPrice.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.link.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.link.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.householdIncome.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.householdIncome.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.householdIncome.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.householdIncome.description'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan30.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan30.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan48.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan48.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan48.desription'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan48.desription'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan75.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan75.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan75.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan75.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan110.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan110.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan110.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.lessThan110.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.moreThan110.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.moreThan110.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.moreThan110.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.moreThan110.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.stickerPrice.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.stickerPrice.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.stickerPrice.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.stickerPrice.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.inState.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.inState.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.inState.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.inState.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.outState.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.outState.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.outState.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.outState.description'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(12)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.privateTuition.title'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.privateTuition.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.privateTuition.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.privateTuition.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.otherCosts.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.otherCosts.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.otherCosts.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.otherCosts.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.averageHousing.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.averageHousing.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.averageHousing.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.averageHousing.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.booksAndSupplies.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.booksAndSupplies.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.booksAndSupplies.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.booksAndSupplies.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.estimatedPersonalExpenses.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.estimatedPersonalExpenses.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.estimatedPersonalExpenses.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.estimatedPersonalExpenses.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.transportation.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.transportation.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsTuitionData.transportation.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsTuitionData.transportation.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.sectionHeader.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.sectionHeader.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.sectionHeader.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.sectionHeader.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.applyforFederalAid.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.applyforFederalAid.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.applyforFederalAid.url'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.applyforFederalAid.url'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.applyforAidwithCSS.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.applyforAidwithCSS.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.applyforAidwithCSS.url'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.applyforAidwithCSS.url'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.CalEFC.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.CalEFC.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.CalEFC.url'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.CalEFC.url'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.findScholar.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.findScholar.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.findScholar.url'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.findScholar.url'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.financialAidOfficePhoneNumber.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.financialAidOfficePhoneNumber.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsNextStepsData.financialAidOfficePhoneNumber.erroMessage'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsNextStepsData.financialAidOfficePhoneNumber.erroMessage'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsScholarshipPromoData.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsScholarshipPromoData.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsScholarshipPromoData.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsScholarshipPromoData.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.costsScholarshipPromoData.url'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.costsScholarshipPromoData.url'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.housingCostLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.housingCostLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.firstYearStudentsLivingOnCampusLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.firstYearStudentsLivingOnCampusLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.firstYearStudensRequiredToLiveOnCampusLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.firstYearStudensRequiredToLiveOnCampusLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.firstYearStudentsAllowedToHaveCarsLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.firstYearStudentsAllowedToHaveCarsLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.petsAllowedLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.petsAllowedLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.housingOptions.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeHousingSectionData.housingOptions.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.sectionHeader.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.sectionHeader.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.sectionHeader.description'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.sectionHeader.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.visitCollegeWebsite.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.visitCollegeWebsite.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.visitCollegeWebsite.url'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.visitCollegeWebsite.url'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.netCostCalculator.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.netCostCalculator.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.netCostCalculator.url'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.netCostCalculator.url'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.viewOnlineApplication.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.viewOnlineApplication.title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.viewOnlineApplication.url'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.campusData.nextStepsData.viewOnlineApplication.url'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeExtracurricularData.sectionHeader.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeExtracurricularData.sectionHeader.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeExtracurricularData.sports.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeExtracurricularData.sports.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeExtracurricularData.sports.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeExtracurricularData.sports.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeExtracurricularData.activities.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeExtracurricularData.activities.title'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeSummarySectionData.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeSummarySectionData.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.campusLifeSummarySectionData.description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.campusLifeSummarySectionData.description'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.totalUndergraduatesLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.totalUndergraduatesLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.totalGraduatesLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.totalGraduatesLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.fullTimeEnrollmentLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.fullTimeEnrollmentLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.partTimeEnrollmentLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.enrollmentSection.partTimeEnrollmentLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.africanAmericanLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.africanAmericanLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.asianLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.asianLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.hispanicLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.hispanicLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.multiracialLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.multiracialLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.nativeAmericanLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.nativeAmericanLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.pacificIslanderLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.pacificIslanderLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.unknownLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.unknownLabel'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.whiteLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.whiteLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.internationalLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.raceAndEthnicitySection.internationalLabel'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.studentPrimaryResidenceSection.title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.studentPrimaryResidenceSection.title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.studentPrimaryResidenceSection.outOfStateLabel'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.campusData.studentBodySectionData.studentPrimaryResidenceSection.outOfStateLabel'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.metaContent.titleSuffix'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.metaContent.titleSuffix'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-important-dates'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-important-dates'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-important-dates-p1_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-important-dates-p1_title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-important-dates-no-link_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-important-dates-no-link_title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p1_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p1_title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p2_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p2_title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p3_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p3_title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p4_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p4_title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p5_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p5_title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p6_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-p6_title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-acceptance-and-grad-rates'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-acceptance-and-grad-rates'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-acceptance-and-grad-rates_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-acceptance-and-grad-rates_title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-grad-rate-only'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-grad-rate-only'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-grad-rate-only_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-grad-rate-only_title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-acceptance-rate-only'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-acceptance-rate-only'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-acceptance-rate-only_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-more-about-college-acceptance-rate-only_title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-costs-summary'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-costs-summary'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-costs-summary-p-description_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-costs-summary-p-description_title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-financial-aid'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-financial-aid'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-financial-aid-p1_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-financial-aid-p1_title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-financial-aid-p2_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-financial-aid-p2_title'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(12)')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-tuition'] = el.get('href')
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-tuition'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-tuition-p-description'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-tuition-p-description'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-tuition-p-description_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-costs-tuition-p-description_title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-admissions-admissions-summary'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-admissions-admissions-summary'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.cp-admissions-admissions-summary-p-description_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.cp-admissions-admissions-summary-p-description_title'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-bf-scholarship-tout'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-bf-scholarship-tout'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-bf-scholarship-tout_overview'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-bf-scholarship-tout_overview'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.null'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.null'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.null_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.null_title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-bf-scholarship-tout_confirm-interaction'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-bf-scholarship-tout_confirm-interaction'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.colleges-rms-tout'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.colleges-rms-tout'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.colleges-rms-tout_overview'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.colleges-rms-tout_overview'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.colleges-rms-tout_confirm-interaction'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.colleges-rms-tout_confirm-interaction'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-data-disclaimer'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-data-disclaimer'] = None

    el = soup.select_one('html:nth-of-type(1)')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-data-disclaimer_overview'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-data-disclaimer_overview'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.colleges-majors-tout'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.colleges-majors-tout'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.colleges-majors-tout_overview'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.colleges-majors-tout_overview'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.colleges-majors-tout_confirm-interaction'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.colleges-majors-tout_confirm-interaction'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout-auth'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout-auth'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout-auth_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout-auth_title'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout-generic'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout-generic'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout-generic_title'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.pageProps.cmsContent.college-profile-common-app-tout-generic_title'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.props.__N_SSP'] = el.get_text(strip=True)
    else:
        data['raw_next_data.props.__N_SSP'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.page'] = el.get_text(strip=True)
    else:
        data['raw_next_data.page'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > link:nth-of-type(2)')
    if el:
        data['raw_next_data.query.id'] = el.get('href')
    else:
        data['raw_next_data.query.id'] = None

    el = soup.select_one('html:nth-of-type(1) > head:nth-of-type(1) > script:nth-of-type(22)')
    if el:
        data['raw_next_data.buildId'] = el.get('src')
    else:
        data['raw_next_data.buildId'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.isFallback'] = el.get_text(strip=True)
    else:
        data['raw_next_data.isFallback'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.isExperimentalCompile'] = el.get_text(strip=True)
    else:
        data['raw_next_data.isExperimentalCompile'] = None

    el = soup.select_one('style#onetrust-style')
    if el:
        data['raw_next_data.gssp'] = el.get_text(strip=True)
    else:
        data['raw_next_data.gssp'] = None

    el = soup.select_one('script#__NEXT_DATA__')
    if el:
        data['raw_next_data.scriptLoader'] = el.get_text(strip=True)
    else:
        data['raw_next_data.scriptLoader'] = None

    return data
```

## 📁 `pages/0_0_0_0_documentation.py`

```python
import streamlit as st
import re
from pathlib import Path
from datetime import datetime

# =========================================================
# 🚨 MUST BE FIRST STREAMLIT COMMAND
# =========================================================
st.set_page_config(
    page_title="📘 Application Documentation",
    page_icon="📘",
    layout="wide"
)

# =========================================================
# UI Header
# =========================================================
st.title("📘 Application Documentation")
st.caption("Automatically generated from structured page_doc(...) blocks")

# =========================================================
# Paths
# =========================================================
BASE_DIR = Path(__file__).resolve().parents[1]
DOC_DIR = BASE_DIR / "data" / "documentation"
RAW_PATH = DOC_DIR / "raw_page_docs.txt"
OUT_PATH = DOC_DIR / "pages_overview.md"

DOC_DIR.mkdir(parents=True, exist_ok=True)

# =========================================================
# Robust Regex for page_doc blocks
# Matches your actual raw_page_docs.txt format
# =========================================================
BLOCK_RE = re.compile(
    r"page_doc\s*\(\s*"
    r"title\s*=\s*\"(.*?)\"\s*,\s*"
    r"file\s*=\s*\"(.*?)\"\s*,\s*"
    r"purpose\s*=\s*\"\"\"\s*(.*?)\s*\"\"\"\s*,\s*"
    r"inputs\s*=\s*\"\"\"\s*(.*?)\s*\"\"\"\s*,\s*"
    r"outputs\s*=\s*\"\"\"\s*(.*?)\s*\"\"\"\s*,\s*"
    r"when_to_use\s*=\s*\"\"\"\s*(.*?)\s*\"\"\"\s*"
    r"\)",
    re.DOTALL | re.IGNORECASE,
)

# =========================================================
# Markdown Builder
# =========================================================
def build_docs(raw_text: str):
    matches = BLOCK_RE.findall(raw_text)

    if not matches:
        return None, 0

    md = []
    md.append("# 📘 Application Page Documentation\n")
    md.append(f"_Auto-generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}_\n")
    md.append("---\n")

    for idx, (title, file, purpose, inputs, outputs, when) in enumerate(matches, start=1):
        md.append(f"## {idx}. 📄 {title.strip()}\n")
        md.append(f"**File:** `{file.strip()}`\n")

        md.append("### 🎯 Purpose\n")
        md.append(purpose.strip() + "\n")

        md.append("### 📥 Inputs\n")
        md.append(inputs.strip() + "\n")

        md.append("### 📤 Outputs / Visuals\n")
        md.append(outputs.strip() + "\n")

        md.append("### ⏱ When to Use\n")
        md.append(when.strip() + "\n")

        md.append("---\n")

    return "\n".join(md), len(matches)

# =========================================================
# Processing Logic
# =========================================================
if not RAW_PATH.exists():
    st.warning("ℹ️ raw_page_docs.txt not found.")
    st.info("Create the file at: data/documentation/raw_page_docs.txt")
    st.stop()

raw_text = RAW_PATH.read_text(encoding="utf-8")
markdown_text, count = build_docs(raw_text)

if not markdown_text:
    st.error("❌ No valid page_doc(...) blocks detected.")
    st.info("Check formatting in raw_page_docs.txt")
    st.stop()

# Write Markdown Artifact
OUT_PATH.write_text(markdown_text, encoding="utf-8")

# =========================================================
# Status Panel
# =========================================================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📄 Pages Parsed", count)

with col2:
    st.metric("📂 Source File", RAW_PATH.name)

with col3:
    st.metric("📝 Output File", OUT_PATH.name)

st.success("✅ Documentation generated successfully")

# =========================================================
# Viewer Controls
# =========================================================
st.divider()

view_mode = st.radio(
    "View Mode",
    ["📖 Rendered Documentation", "📝 Raw Markdown"],
    horizontal=True
)

# =========================================================
# Display
# =========================================================
if view_mode == "📖 Rendered Documentation":
    st.markdown(markdown_text)
else:
    st.code(markdown_text, language="markdown")

# =========================================================
# Developer Diagnostics (optional)
# =========================================================
with st.expander("🛠 Debug / Diagnostics"):
    st.write("Regex pattern:")
    st.code(BLOCK_RE.pattern)

    st.write("First 1000 chars of raw input:")
    st.code(raw_text[:1000])


# import streamlit as st
# import re
# from pathlib import Path

# # -------------------------------------------------
# # Page Config
# # -------------------------------------------------
# st.set_page_config(page_title="📘 Application Documentation", layout="wide")
# st.title("📘 Application Documentation")
# st.caption("Automatically generated from page_doc(...) blocks")

# # -------------------------------------------------
# # Paths
# # -------------------------------------------------
# BASE_DIR = Path(__file__).resolve().parents[1]
# DOC_DIR = BASE_DIR / "data" / "documentation"
# RAW_PATH = DOC_DIR / "raw_page_docs.txt"
# OUT_PATH = DOC_DIR / "pages_overview.md"

# DOC_DIR.mkdir(parents=True, exist_ok=True)

# # -------------------------------------------------
# # Regex for page_doc blocks
# # -------------------------------------------------
# BLOCK_RE = re.compile(
#     r"page_doc\s*\(\s*"
#     r"title=\"\"\"(.*?)\"\"\"\s*,\s*"
#     r"file=\"\"\"(.*?)\"\"\"\s*,\s*"
#     r"purpose=\"\"\"(.*?)\"\"\"\s*,\s*"
#     r"inputs=\"\"\"(.*?)\"\"\"\s*,\s*"
#     r"outputs=\"\"\"(.*?)\"\"\"\s*,\s*"
#     r"when_to_use=\"\"\"(.*?)\"\"\"\s*"
#     r"\)",
#     re.DOTALL,
# )

# # -------------------------------------------------
# # Auto-build Markdown if raw exists
# # -------------------------------------------------
# def build_docs(raw_text: str) -> str:
#     matches = BLOCK_RE.findall(raw_text)

#     if not matches:
#         return None

#     md = ["# 📘 Application Page Documentation\n"]

#     for title, file, purpose, inputs, outputs, when in matches:
#         md.append(f"## 📄 {title}\n")
#         md.append(f"**File:** `{file}`\n")
#         md.append("**Purpose**  \n" + purpose + "\n")
#         md.append("**Inputs**  \n" + inputs + "\n")
#         md.append("**Outputs / Visuals**  \n" + outputs + "\n")
#         md.append("**When to use**  \n" + when + "\n")
#         md.append("---\n")

#     return "\n".join(md)


# # -------------------------------------------------
# # Processing Logic
# # -------------------------------------------------
# if RAW_PATH.exists():
#     raw_text = RAW_PATH.read_text(encoding="utf-8")

#     md = build_docs(raw_text)

#     if md:
#         # write/update markdown automatically
#         OUT_PATH.write_text(md, encoding="utf-8")
#         st.success("✅ Documentation auto-generated from raw_page_docs.txt")
#     else:
#         st.error("⚠️ raw_page_docs.txt found but no valid page_doc blocks detected.")
# else:
#     st.warning("ℹ️ No raw_page_docs.txt found. Paste NotebookLM output into that file.")

# # -------------------------------------------------
# # Display Documentation
# # -------------------------------------------------
# if OUT_PATH.exists():
#     st.markdown("---")
#     st.markdown(OUT_PATH.read_text(encoding="utf-8"))
# else:
#     st.info("Documentation file not yet generated.")


# page_doc(
#     title="""Research Landscape Explorer""",
#     file="""app.py""",
#     purpose="""Acts as the central dashboard to visualize academic metadata using knowledge maps, word cloud analysis, and bibliometrics to compare journals and conference papers.""",
#     inputs="""Academic metadata from WoS, Scopus, OpenAlex, or Semantic Scholar in CSV/JSON format.""",
#     outputs="""Interactive word clouds, keyword co-occurrence knowledge graphs, and temporal topic evolution charts.""",
#     when_to_use="""Exploration and PRISMA-adjacent systematic landscape analysis."""
# )

# page_doc(
#     title="""PhD Mapping and Project Traceability""",
#     file="""pages/01_PhD_Mapping.py""",
#     purpose="""Visualizes the flow between high-level research themes, specific research questions, and individual research papers using a multi-layer Sankey structure.""",
#     inputs="""Research themes, research questions, and project target lists (Paper 1-4).""",
#     outputs="""Plotly-based Sankey diagrams illustrating methodological convergence and justified divergence.""",
#     when_to_use="""Research design, project exploration, and proposal writing."""
# )

# page_doc(
#     title="""NotebookLM Prompt Orchestrator""",
#     file="""pages/03_NotebookLM_Master.py""",
#     purpose="""Orchestrates the synthesis process by grouping relevant research papers by batch_id to generate structured prompts for the NotebookLM synthesis engine.""",
#     inputs="""CSV data containing paper references and batch identifiers.""",
#     outputs="""Ready-to-paste prompts tailored for batch-wise research synthesis.""",
#     when_to_use="""Preprocessing and prompt engineering for synthesis tasks."""
# )

# page_doc(
#     title="""LaTeX Build and Aux Analysis""",
#     file="""pages/05_aux.py""",
#     purpose="""Analyzes LaTeX build logs and auxiliary files to provide debugging insights and document structural verification.""",
#     inputs="""LaTeX .log files, stdout.txt, and .aux files.""",
#     outputs="""Highlighted lists of errors, warnings, overfull boxes, and parsed tables of document labels and citations.""",
#     when_to_use="""Debugging and document verification during the reporting phase."""
# )

# page_doc(
#     title="""LaTeX Converter with Hallucination Mitigation""",
#     file="""pages/08_latex_converter_with_hallucination_mitigation.py""",
#     purpose="""Transforms generated research content into LaTeX format while implementing validation checks to ensure citation accuracy and reduce model hallucinations.""",
#     inputs="""Raw research text and associated BibTeX citation keys.""",
#     outputs="""Validated, LaTeX-ready .tex files with grounded citations.""",
#     when_to_use="""Reporting and final assembly with quality control."""
# )

# page_doc(
#     title="""ACL Anthology BibTeX Linker""",
#     file="""pages/10_acl_anthology.py""",
#     purpose="""Parses extracted volume links from the ACL Anthology and converts them into standardized BibTeX download URLs.""",
#     inputs="""extracted.json from ACL Anthology venue data.""",
#     outputs="""Searchable tables of volume titles, original paths, and functional BibTeX URLs for bulk download list generation.""",
#     when_to_use="""Literature search and bibliographic data gathering."""
# )

# page_doc(
#     title="""ACL Volume Bib Downloader""",
#     file="""pages/12_ACL_Volume_Bib_Downloader.py""",
#     purpose="""Performs automated batch retrieval of BibTeX files for identified ACL Anthology volumes to populate local research databases.""",
#     inputs="""Generated lists of ACL BibTeX download URLs.""",
#     outputs="""Local .bib files stored in the data/acl_anthology/ directory and success/failure logs.""",
#     when_to_use="""Data acquisition and bibliographic preprocessing."""
# )

# page_doc(
#     title="""Keyword Co-occurrence Analysis""",
#     file="""pipeline/cooccurrence.py""",
#     purpose="""Processes cleaned academic metadata to calculate relationship strengths between keywords for knowledge mapping.""",
#     inputs="""Cleaned and normalized keyword data from the research pipeline.""",
#     outputs="""Relationship matrices and edge data for network visualization.""",
#     when_to_use="""Preprocessing and intermediate modeling stage."""
# )

# page_doc(
#     title="""Interactive Network Visualization""",
#     file="""viz/network.py""",
#     purpose="""Generates interactive graphical representations of research keyword relationships to identify thematic clusters.""",
#     inputs="""Co-occurrence data and node-edge relationship matrices.""",
#     outputs="""Interactive Plotly or NetworkX visualizations of knowledge graphs.""",
#     when_to_use="""Exploration and thematic evaluation."""
# )
```

## 📁 `pages/0_CSV_assessment.py`

```python
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ======================================
# PAGE CONFIG
# ======================================

st.set_page_config(
    page_title="📊 Excel Multi-Sheet Explorer",
    layout="wide"
)

st.title("📊 Excel Dataset Explorer")
st.caption("Upload or browse Excel files and explore all sheets interactively")

DATA_DIR = Path("data")

# ======================================
# FILE SELECTION
# ======================================

st.sidebar.header("📂 Data Source")

source_mode = st.sidebar.radio(
    "Choose data source:",
    ["Upload Excel", "Browse data/ folder"]
)

excel_file = None
file_name = None

# ---------- Upload ----------
if source_mode == "Upload Excel":
    uploaded_file = st.sidebar.file_uploader(
        "Upload Excel file",
        type=["xlsx", "xls"]
    )

    if uploaded_file:
        excel_file = uploaded_file
        file_name = uploaded_file.name

# ---------- Browse Folder ----------
else:
    excel_files = sorted(DATA_DIR.glob("*.xlsx"))

    if not excel_files:
        st.warning("No Excel files found in data/")
    else:
        selected_path = st.sidebar.selectbox(
            "Select Excel file",
            excel_files,
            format_func=lambda p: p.name
        )
        excel_file = selected_path
        file_name = selected_path.name


if excel_file is None:
    st.info("👈 Upload or select an Excel file to begin.")
    st.stop()

# ======================================
# LOAD EXCEL (NO CACHE HERE!)
# ======================================

def load_excel(file):
    """Load Excel file safely (do NOT cache ExcelFile objects)."""
    return pd.ExcelFile(file)

xls = load_excel(excel_file)
sheet_names = xls.sheet_names

st.success(f"Loaded: **{file_name}**")
st.write(f"Sheets detected: `{len(sheet_names)}`")

# ======================================
# SHEET SELECTION
# ======================================

selected_sheet = st.selectbox(
    "📄 Select Sheet",
    sheet_names
)

# ======================================
# LOAD SHEET (CACHE SAFE)
# ======================================

@st.cache_data(show_spinner="Loading sheet...")
def load_sheet(file, sheet_name):
    """Load one sheet as DataFrame (cacheable)."""
    return pd.read_excel(file, sheet_name=sheet_name)

df = load_sheet(excel_file, selected_sheet)

# ======================================
# OVERVIEW
# ======================================

st.subheader("🔍 Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Rows", len(df))
col2.metric("Columns", len(df.columns))
col3.metric("Missing Cells", int(df.isna().sum().sum()))
col4.metric("Memory (MB)", round(df.memory_usage(deep=True).sum() / 1e6, 2))

# ======================================
# DATA PREVIEW
# ======================================

st.subheader("📋 Data Preview")
st.dataframe(df, use_container_width=True)

# ======================================
# COLUMN PROFILING
# ======================================

st.subheader("🧬 Column Profiling")

profile = pd.DataFrame({
    "dtype": df.dtypes.astype(str),
    "missing": df.isna().sum(),
    "unique": df.nunique()
})

st.dataframe(profile, use_container_width=True)

# ======================================
# STATISTICS
# ======================================

numeric_cols = df.select_dtypes(include="number").columns.tolist()

if numeric_cols:
    st.subheader("📈 Descriptive Statistics")
    st.dataframe(df[numeric_cols].describe().T, use_container_width=True)
else:
    st.info("No numeric columns detected.")

# ======================================
# INTERACTIVE FILTERING
# ======================================

st.subheader("🎛️ Interactive Filtering")

filter_col = st.selectbox(
    "Filter column",
    ["None"] + df.columns.tolist()
)

filtered_df = df.copy()

if filter_col != "None":
    if pd.api.types.is_numeric_dtype(df[filter_col]):
        min_val = float(df[filter_col].min())
        max_val = float(df[filter_col].max())

        value_range = st.slider(
            f"Select range for {filter_col}",
            min_val,
            max_val,
            (min_val, max_val)
        )

        filtered_df = df[df[filter_col].between(*value_range)]

    else:
        unique_vals = sorted(df[filter_col].dropna().astype(str).unique().tolist())

        selected_vals = st.multiselect(
            f"Select values for {filter_col}",
            unique_vals,
            default=unique_vals[:5]
        )

        filtered_df = df[df[filter_col].astype(str).isin(selected_vals)]

st.write(f"Filtered rows: {len(filtered_df)}")
st.dataframe(filtered_df, use_container_width=True)

# ======================================
# VISUALIZATION
# ======================================

st.subheader("📊 Visualization")

if len(numeric_cols) >= 1:
    x_col = st.selectbox("X Axis", numeric_cols)
    y_col = st.selectbox(
        "Y Axis",
        numeric_cols,
        index=1 if len(numeric_cols) > 1 else 0
    )

    chart_type = st.radio(
        "Chart Type",
        ["Scatter", "Line", "Histogram", "Box"],
        horizontal=True
    )

    if chart_type == "Scatter":
        fig = px.scatter(filtered_df, x=x_col, y=y_col)

    elif chart_type == "Line":
        fig = px.line(filtered_df, x=x_col, y=y_col)

    elif chart_type == "Histogram":
        fig = px.histogram(filtered_df, x=x_col)

    elif chart_type == "Box":
        fig = px.box(filtered_df, y=y_col)

    st.plotly_chart(fig, use_container_width=True)

else:
    st.warning("No numeric columns available for plotting.")

# ======================================
# CORRELATION HEATMAP
# ======================================

if len(numeric_cols) >= 2:
    st.subheader("🔥 Correlation Matrix")

    corr = df[numeric_cols].corr()

    fig = px.imshow(
        corr,
        text_auto=True,
        aspect="auto",
        title="Correlation Heatmap"
    )

    st.plotly_chart(fig, use_container_width=True)

# ======================================
# FOOTER
# ======================================

st.caption("✅ Excel Explorer — Safe caching enabled (Option A)")


# import streamlit as st
# import pandas as pd
# import plotly.express as px
# from pathlib import Path

# # ======================================
# # PAGE CONFIG
# # ======================================

# st.set_page_config(
#     page_title="📊 Excel Multi-Sheet Explorer",
#     layout="wide"
# )

# st.title("📊 Excel Dataset Explorer")
# st.caption("Upload or browse Excel files and explore all sheets interactively")

# DATA_DIR = Path("data")

# # ======================================
# # FILE SELECTION
# # ======================================

# st.sidebar.header("📂 Data Source")

# source_mode = st.sidebar.radio(
#     "Choose data source:",
#     ["Upload Excel", "Browse data/ folder"]
# )

# excel_file = None
# file_name = None

# # ---------- Upload ----------
# if source_mode == "Upload Excel":
#     uploaded_file = st.sidebar.file_uploader(
#         "Upload Excel file",
#         type=["xlsx", "xls"]
#     )

#     if uploaded_file:
#         excel_file = uploaded_file
#         file_name = uploaded_file.name

# # ---------- Browse Folder ----------
# else:
#     excel_files = sorted(DATA_DIR.glob("*.xlsx"))

#     if not excel_files:
#         st.warning("No Excel files found in data/")
#     else:
#         selected_path = st.sidebar.selectbox(
#             "Select Excel file",
#             excel_files,
#             format_func=lambda p: p.name
#         )
#         excel_file = selected_path
#         file_name = selected_path.name


# if excel_file is None:
#     st.info("👈 Upload or select an Excel file to begin.")
#     st.stop()

# # ======================================
# # LOAD EXCEL
# # ======================================

# @st.cache_data
# def load_excel(file):
#     return pd.ExcelFile(file)

# xls = load_excel(excel_file)
# sheet_names = xls.sheet_names

# st.success(f"Loaded: **{file_name}**")
# st.write(f"Sheets detected: `{len(sheet_names)}`")

# # ======================================
# # SHEET SELECTION
# # ======================================

# selected_sheet = st.selectbox(
#     "📄 Select Sheet",
#     sheet_names
# )

# @st.cache_data
# def load_sheet(file, sheet):
#     return pd.read_excel(file, sheet_name=sheet)

# df = load_sheet(excel_file, selected_sheet)

# # ======================================
# # OVERVIEW
# # ======================================

# st.subheader("🔍 Dataset Overview")

# col1, col2, col3, col4 = st.columns(4)
# col1.metric("Rows", len(df))
# col2.metric("Columns", len(df.columns))
# col3.metric("Missing Cells", int(df.isna().sum().sum()))
# col4.metric("Memory (MB)", round(df.memory_usage(deep=True).sum() / 1e6, 2))

# # ======================================
# # DATA PREVIEW
# # ======================================

# st.subheader("📋 Data Preview")

# st.dataframe(df, use_container_width=True)

# # ======================================
# # COLUMN PROFILING
# # ======================================

# st.subheader("🧬 Column Profiling")

# profile = pd.DataFrame({
#     "dtype": df.dtypes.astype(str),
#     "missing": df.isna().sum(),
#     "unique": df.nunique()
# })

# st.dataframe(profile, use_container_width=True)

# # ======================================
# # STATISTICS
# # ======================================

# numeric_cols = df.select_dtypes(include="number").columns.tolist()

# if numeric_cols:
#     st.subheader("📈 Descriptive Statistics")
#     st.dataframe(df[numeric_cols].describe().T, use_container_width=True)

# # ======================================
# # INTERACTIVE FILTERING
# # ======================================

# st.subheader("🎛️ Interactive Filtering")

# filter_col = st.selectbox(
#     "Filter column",
#     ["None"] + df.columns.tolist()
# )

# filtered_df = df.copy()

# if filter_col != "None":
#     if pd.api.types.is_numeric_dtype(df[filter_col]):
#         min_val = float(df[filter_col].min())
#         max_val = float(df[filter_col].max())
#         value_range = st.slider(
#             f"Select range for {filter_col}",
#             min_val, max_val, (min_val, max_val)
#         )
#         filtered_df = df[df[filter_col].between(*value_range)]

#     else:
#         unique_vals = df[filter_col].dropna().unique().tolist()
#         selected_vals = st.multiselect(
#             f"Select values for {filter_col}",
#             unique_vals,
#             default=unique_vals[:5]
#         )
#         filtered_df = df[df[filter_col].isin(selected_vals)]

# st.write(f"Filtered rows: {len(filtered_df)}")
# st.dataframe(filtered_df, use_container_width=True)

# # ======================================
# # VISUALIZATION
# # ======================================

# st.subheader("📊 Visualization")

# if len(numeric_cols) >= 1:
#     x_col = st.selectbox("X Axis", numeric_cols)
#     y_col = st.selectbox("Y Axis", numeric_cols, index=1 if len(numeric_cols) > 1 else 0)

#     chart_type = st.radio(
#         "Chart Type",
#         ["Scatter", "Line", "Histogram", "Box"]
#     )

#     if chart_type == "Scatter":
#         fig = px.scatter(filtered_df, x=x_col, y=y_col)

#     elif chart_type == "Line":
#         fig = px.line(filtered_df, x=x_col, y=y_col)

#     elif chart_type == "Histogram":
#         fig = px.histogram(filtered_df, x=x_col)

#     elif chart_type == "Box":
#         fig = px.box(filtered_df, y=y_col)

#     st.plotly_chart(fig, use_container_width=True)

# else:
#     st.warning("No numeric columns available for plotting.")

# # ======================================
# # CORRELATION HEATMAP
# # ======================================

# if len(numeric_cols) >= 2:
#     st.subheader("🔥 Correlation Matrix")

#     corr = df[numeric_cols].corr()
#     fig = px.imshow(
#         corr,
#         text_auto=True,
#         aspect="auto",
#         title="Correlation Heatmap"
#     )
#     st.plotly_chart(fig, use_container_width=True)
```

## 📁 `pages/10_entity_mapper.py`

```python
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from rapidfuzz import process, fuzz

# =========================================================
# CONFIG
# =========================================================

MAPPING_FILE = Path("data/entity_mapping.json")
LEFT_KEY = "university"
RIGHT_KEY = "tablescraper-selected-row 2"

st.set_page_config(page_title="🧠 Entity Mapper", layout="wide")
st.title("🧠 University Entity Mapping Engine")

# =========================================================
# UTILITIES
# =========================================================

def normalize(text: str) -> str:
    return str(text).lower().strip()


def load_mapping():
    if MAPPING_FILE.exists():
        try:
            return json.loads(MAPPING_FILE.read_text())
        except Exception:
            pass
    return {}


def save_mapping(mapping: dict):
    MAPPING_FILE.parent.mkdir(parents=True, exist_ok=True)
    MAPPING_FILE.write_text(
        json.dumps(mapping, indent=2, ensure_ascii=False)
    )


@st.cache_data
def load_csv(file):
    return pd.read_csv(file)


def fuzzy_candidates(query, choices, limit=5):
    return process.extract(
        query,
        choices,
        scorer=fuzz.token_sort_ratio,
        limit=limit
    )

# =========================================================
# LOAD MAPPING MEMORY
# =========================================================

entity_mapping = load_mapping()

# =========================================================
# FILE UPLOAD
# =========================================================

col1, col2 = st.columns(2)

with col1:
    rank_file = st.file_uploader(
        "📊 Upload Rankings CSV",
        type="csv"
    )

with col2:
    link_file = st.file_uploader(
        "🔗 Upload Scraper CSV",
        type="csv"
    )

if not rank_file or not link_file:
    st.info("Upload both CSV files to begin.")
    st.stop()

df_rank = load_csv(rank_file)
df_link = load_csv(link_file)

df_rank.columns = df_rank.columns.str.strip()
df_link.columns = df_link.columns.str.strip()

# =========================================================
# BUILD LOOKUP SET
# =========================================================

left_values = df_rank[LEFT_KEY].dropna().astype(str).unique().tolist()
right_values = df_link[RIGHT_KEY].dropna().astype(str).unique().tolist()

normalized_right = {normalize(v): v for v in right_values}

# =========================================================
# APPLY EXISTING MAPPING
# =========================================================

def resolve_entity(name):
    key = normalize(name)
    return entity_mapping.get(key)

df_rank["_mapped"] = df_rank[LEFT_KEY].apply(resolve_entity)

# =========================================================
# EXACT MATCH PASS
# =========================================================

def exact_match(name):
    key = normalize(name)
    return normalized_right.get(key)

df_rank["_exact"] = df_rank[LEFT_KEY].apply(exact_match)

df_rank["_final_match"] = df_rank["_mapped"].combine_first(df_rank["_exact"])

# =========================================================
# UNMATCHED
# =========================================================

unmatched = df_rank[df_rank["_final_match"].isna()][LEFT_KEY].unique().tolist()

# =========================================================
# DASHBOARD
# =========================================================

st.subheader("📊 Matching Overview")

c1, c2, c3 = st.columns(3)
c1.metric("Total Universities", len(left_values))
c2.metric("Matched", df_rank["_final_match"].notna().sum())
c3.metric("Unmatched", len(unmatched))

# =========================================================
# UNMATCHED RESOLUTION UI
# =========================================================

if unmatched:
    st.subheader("⚠️ Resolve Unmatched Universities")

    for uni in unmatched:
        with st.expander(f"🏫 {uni}", expanded=False):

            candidates = fuzzy_candidates(uni, right_values)

            labels = [f"{name}  ({score:.1f}%)" for name, score, _ in candidates]
            label_to_value = {
                f"{name}  ({score:.1f}%)": name
                for name, score, _ in candidates
            }

            selected_label = st.selectbox(
                "Suggested match:",
                ["-- Skip --"] + labels,
                key=f"select_{uni}"
            )

            colA, colB = st.columns(2)

            with colA:
                approve = st.button("✅ Approve Mapping", key=f"approve_{uni}")

            with colB:
                manual = st.text_input(
                    "✍️ Or enter manually:",
                    key=f"manual_{uni}"
                )

            if approve and selected_label != "-- Skip --":
                resolved = label_to_value[selected_label]
                entity_mapping[normalize(uni)] = resolved
                save_mapping(entity_mapping)
                st.success(f"Mapped → {resolved}")
                st.experimental_rerun()

            if manual:
                entity_mapping[normalize(uni)] = manual
                save_mapping(entity_mapping)
                st.success(f"Manually mapped → {manual}")
                st.experimental_rerun()

else:
    st.success("🎉 All universities are matched!")

# =========================================================
# FINAL MERGE
# =========================================================

df_rank["_resolved_key"] = df_rank["_final_match"].fillna(df_rank[LEFT_KEY])

merged = pd.merge(
    df_rank,
    df_link,
    left_on="_resolved_key",
    right_on=RIGHT_KEY,
    how="left"
)

drop_cols = ["_mapped", "_exact", "_final_match", "_resolved_key"]
merged.drop(columns=[c for c in drop_cols if c in merged.columns], inplace=True)

# =========================================================
# PREVIEW + EXPORT
# =========================================================

st.subheader("✅ Merged Preview")
st.dataframe(merged.head(50), use_container_width=True)

csv_bytes = merged.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download merged_with_entities.csv",
    data=csv_bytes,
    file_name="merged_with_entities.csv",
    mime="text/csv"
)

# =========================================================
# VIEW ENTITY MEMORY
# =========================================================

with st.expander("🧠 View Entity Mapping Memory"):
    st.json(entity_mapping)
```

## 📁 `pages/11_entity_mapping_table.py`

```python
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from rapidfuzz import process, fuzz

# =========================================================
# CONFIG
# =========================================================

MAPPING_FILE = Path("data/entity_mapping.json")
LEFT_KEY = "university"
RIGHT_KEY = "tablescraper-selected-row 2"
TOP_K = 2

st.set_page_config(page_title="🧠 Entity Mapper Table", layout="wide")
st.title("🧠 University Entity Mapping (Table Review)")

# =========================================================
# UTILITIES
# =========================================================

def normalize(text: str) -> str:
    return str(text).lower().strip()


def load_mapping():
    if MAPPING_FILE.exists():
        try:
            return json.loads(MAPPING_FILE.read_text())
        except Exception:
            pass
    return {}


def save_mapping(mapping: dict):
    MAPPING_FILE.parent.mkdir(parents=True, exist_ok=True)
    MAPPING_FILE.write_text(
        json.dumps(mapping, indent=2, ensure_ascii=False)
    )


@st.cache_data
def load_csv(file):
    return pd.read_csv(file)


def fuzzy_top_k(query, choices, k=TOP_K):
    matches = process.extract(
        query,
        choices,
        scorer=fuzz.token_sort_ratio,
        limit=k
    )
    return matches

# =========================================================
# LOAD MEMORY
# =========================================================

entity_mapping = load_mapping()

# =========================================================
# FILE UPLOAD
# =========================================================

c1, c2 = st.columns(2)

with c1:
    rank_file = st.file_uploader("📊 Upload Rankings (combined_ranking.csv) CSV", type="csv")

with c2:
    link_file = st.file_uploader("🔗 Upload Scraper (University_Links.csv) CSV", type="csv")

if not rank_file or not link_file:
    st.info("Upload both CSV files to continue.")
    st.stop()

df_rank = load_csv(rank_file)
df_link = load_csv(link_file)

df_rank.columns = df_rank.columns.str.strip()
df_link.columns = df_link.columns.str.strip()

# =========================================================
# BUILD VALUE SETS
# =========================================================

left_values = sorted(
    df_rank[LEFT_KEY].dropna().astype(str).unique().tolist()
)

right_values = sorted(
    df_link[RIGHT_KEY].dropna().astype(str).unique().tolist()
)

normalized_right = {normalize(v): v for v in right_values}

# =========================================================
# APPLY EXISTING MEMORY + EXACT MATCH
# =========================================================

def resolve_from_memory(name):
    return entity_mapping.get(normalize(name))


def exact_match(name):
    return normalized_right.get(normalize(name))


df_rank["_memory_match"] = df_rank[LEFT_KEY].apply(resolve_from_memory)
df_rank["_exact_match"] = df_rank[LEFT_KEY].apply(exact_match)

df_rank["_resolved"] = df_rank["_memory_match"].combine_first(
    df_rank["_exact_match"]
)

# =========================================================
# FIND UNMATCHED
# =========================================================

unmatched = (
    df_rank[df_rank["_resolved"].isna()][LEFT_KEY]
    .dropna()
    .unique()
    .tolist()
)

# =========================================================
# BUILD REVIEW TABLE
# =========================================================

rows = []

for uni in unmatched:
    candidates = fuzzy_top_k(uni, right_values, k=TOP_K)

    row = {
        "University": uni,
        "Candidate 1": candidates[0][0] if len(candidates) > 0 else "",
        "Score 1": round(candidates[0][1], 1) if len(candidates) > 0 else None,
        "Approve 1": False,
        "Candidate 2": candidates[1][0] if len(candidates) > 1 else "",
        "Score 2": round(candidates[1][1], 1) if len(candidates) > 1 else None,
        "Approve 2": False,
    }

    rows.append(row)

review_df = pd.DataFrame(rows)

# =========================================================
# DASHBOARD METRICS
# =========================================================

st.subheader("📊 Matching Progress")

m1, m2, m3 = st.columns(3)
m1.metric("Total Universities", len(left_values))
m2.metric("Already Matched", df_rank["_resolved"].notna().sum())
m3.metric("Pending Review", len(unmatched))

# =========================================================
# REVIEW TABLE UI
# =========================================================

st.subheader("📝 Review Unmatched Universities")

if review_df.empty:
    st.success("🎉 No unmatched universities remaining!")
else:
    edited_df = st.data_editor(
        review_df,
        use_container_width=True,
        hide_index=True,
        num_rows="fixed",
        column_config={
            "Approve 1": st.column_config.CheckboxColumn(),
            "Approve 2": st.column_config.CheckboxColumn(),
        }
    )

    # =====================================================
    # SAVE APPROVED MAPPINGS
    # =====================================================

    if st.button("💾 Save Approved Mappings"):
        new_mappings = 0

        for _, row in edited_df.iterrows():
            source = normalize(row["University"])

            if row["Approve 1"] and row["Candidate 1"]:
                entity_mapping[source] = row["Candidate 1"]
                new_mappings += 1

            elif row["Approve 2"] and row["Candidate 2"]:
                entity_mapping[source] = row["Candidate 2"]
                new_mappings += 1

        if new_mappings == 0:
            st.warning("⚠️ No mappings selected.")
        else:
            save_mapping(entity_mapping)
            st.success(f"✅ Saved {new_mappings} new mappings!")
            st.experimental_rerun()

# =========================================================
# FINAL MERGE PREVIEW
# =========================================================

df_rank["_final_key"] = df_rank[LEFT_KEY].apply(
    lambda x: entity_mapping.get(normalize(x), x)
)

merged = pd.merge(
    df_rank,
    df_link,
    left_on="_final_key",
    right_on=RIGHT_KEY,
    how="left"
)

merged.drop(
    columns=["_memory_match", "_exact_match", "_resolved", "_final_key"],
    errors="ignore",
    inplace=True
)

st.subheader("✅ Merged Preview")
st.dataframe(merged.head(50), use_container_width=True)

csv_bytes = merged.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download merged_with_entities.csv",
    csv_bytes,
    "merged_with_entities.csv",
    "text/csv"
)

# =========================================================
# VIEW ENTITY MEMORY
# =========================================================

with st.expander("🧠 Entity Mapping Memory"):
    st.json(entity_mapping)
```

## 📁 `pages/12_collegeboard_university_name_mapper.py`

```python
import json
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from rapidfuzz import process, fuzz

# =========================================================
# CONFIG
# =========================================================

MAPPING_FILE = Path("data/university_name_mapping.json")

LEFT_KEY = "university"     # column from ranking / left CSV
RIGHT_KEY = "name"          # column from University_Links.csv

TOP_K = 2

st.set_page_config(
    page_title="🧠 University Name Mapper",
    layout="wide"
)

st.title("🧠 University Name Mapping Dashboard")
st.caption("Match ranking university names with scraper dataset using fuzzy matching")

# =========================================================
# UTILITIES
# =========================================================

def normalize(text: str) -> str:
    """
    Strong normalization for reliable matching.
    """
    if pd.isna(text):
        return ""
    text = str(text).lower().strip()
    text = re.sub(r"[^\w\s]", "", text)   # remove punctuation
    text = re.sub(r"\s+", " ", text)      # normalize spaces
    return text


def load_mapping() -> dict:
    if MAPPING_FILE.exists():
        try:
            return json.loads(MAPPING_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def save_mapping(mapping: dict):
    MAPPING_FILE.parent.mkdir(parents=True, exist_ok=True)
    MAPPING_FILE.write_text(
        json.dumps(mapping, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


@st.cache_data
def load_csv(file) -> pd.DataFrame:
    return pd.read_csv(file)


def fuzzy_top_k(query, choices, k=TOP_K):
    return process.extract(
        query,
        choices,
        scorer=fuzz.token_sort_ratio,
        limit=k
    )

# =========================================================
# LOAD MEMORY
# =========================================================

entity_mapping = load_mapping()

# =========================================================
# FILE UPLOAD
# =========================================================

c1, c2 = st.columns(2)

with c1:
    rank_file = st.file_uploader(
        "📊 Upload Ranking / Reference CSV (must contain 'university' column)",
        type="csv"
    )

with c2:
    link_file = st.file_uploader(
        "🔗 Upload Scraper CSV (University_Links.csv)",
        type="csv"
    )

if not rank_file or not link_file:
    st.info("⬆️ Upload both CSV files to continue.")
    st.stop()

df_rank = load_csv(rank_file)
df_link = load_csv(link_file)

# ---------------------------------------------------------
# Clean column names
# ---------------------------------------------------------

df_rank.columns = df_rank.columns.str.strip()
df_link.columns = df_link.columns.str.strip()

if LEFT_KEY not in df_rank.columns:
    st.error(f"❌ Left CSV must contain column '{LEFT_KEY}'")
    st.stop()

if RIGHT_KEY not in df_link.columns:
    st.error(f"❌ Scraper CSV must contain column '{RIGHT_KEY}'")
    st.stop()

# =========================================================
# BUILD VALUE SETS
# =========================================================

left_values = sorted(
    df_rank[LEFT_KEY].dropna().astype(str).unique().tolist()
)

right_values = sorted(
    df_link[RIGHT_KEY].dropna().astype(str).unique().tolist()
)

normalized_right = {
    normalize(v): v for v in right_values
}

# =========================================================
# APPLY EXISTING MEMORY + EXACT MATCH
# =========================================================

def resolve_from_memory(name):
    return entity_mapping.get(normalize(name))


def exact_match(name):
    return normalized_right.get(normalize(name))


df_rank["_memory_match"] = df_rank[LEFT_KEY].apply(resolve_from_memory)
df_rank["_exact_match"] = df_rank[LEFT_KEY].apply(exact_match)

df_rank["_resolved"] = df_rank["_memory_match"].combine_first(
    df_rank["_exact_match"]
)

# =========================================================
# FIND UNMATCHED
# =========================================================

unmatched = (
    df_rank[df_rank["_resolved"].isna()][LEFT_KEY]
    .dropna()
    .unique()
    .tolist()
)

# =========================================================
# BUILD REVIEW TABLE
# =========================================================

rows = []

for uni in unmatched:
    candidates = fuzzy_top_k(uni, right_values, k=TOP_K)

    row = {
        "University": uni,
        "Candidate 1": candidates[0][0] if len(candidates) > 0 else "",
        "Score 1": round(candidates[0][1], 1) if len(candidates) > 0 else None,
        "Approve 1": False,
        "Candidate 2": candidates[1][0] if len(candidates) > 1 else "",
        "Score 2": round(candidates[1][1], 1) if len(candidates) > 1 else None,
        "Approve 2": False,
    }

    rows.append(row)

review_df = pd.DataFrame(rows)

# =========================================================
# DASHBOARD METRICS
# =========================================================

st.subheader("📊 Matching Progress")

m1, m2, m3 = st.columns(3)
m1.metric("Total Universities", len(left_values))
m2.metric("Already Matched", int(df_rank["_resolved"].notna().sum()))
m3.metric("Pending Review", len(unmatched))

# =========================================================
# REVIEW TABLE UI
# =========================================================

st.subheader("📝 Review Unmatched Universities")

if review_df.empty:
    st.success("🎉 No unmatched universities remaining!")
else:
    edited_df = st.data_editor(
        review_df,
        use_container_width=True,
        hide_index=True,
        num_rows="fixed",
        column_config={
            "Approve 1": st.column_config.CheckboxColumn(),
            "Approve 2": st.column_config.CheckboxColumn(),
        }
    )

    # =====================================================
    # SAVE APPROVED MAPPINGS
    # =====================================================

    if st.button("💾 Save Approved Mappings"):
        new_mappings = 0

        for _, row in edited_df.iterrows():
            source = normalize(row["University"])

            if row["Approve 1"] and row["Candidate 1"]:
                entity_mapping[source] = row["Candidate 1"]
                new_mappings += 1

            elif row["Approve 2"] and row["Candidate 2"]:
                entity_mapping[source] = row["Candidate 2"]
                new_mappings += 1

        if new_mappings == 0:
            st.warning("⚠️ No mappings selected.")
        else:
            save_mapping(entity_mapping)
            st.success(f"✅ Saved {new_mappings} new mappings!")
            st.experimental_rerun()

# =========================================================
# FINAL MERGE PREVIEW
# =========================================================

df_rank["_final_key"] = df_rank[LEFT_KEY].apply(
    lambda x: entity_mapping.get(normalize(x), x)
)

merged = pd.merge(
    df_rank,
    df_link,
    left_on="_final_key",
    right_on=RIGHT_KEY,
    how="left"
)

merged.drop(
    columns=["_memory_match", "_exact_match", "_resolved", "_final_key"],
    errors="ignore",
    inplace=True
)

st.subheader("✅ Merged Preview (University + Scraper Attributes)")
st.dataframe(merged.head(50), use_container_width=True)

csv_bytes = merged.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download merged_university_links.csv",
    csv_bytes,
    "merged_university_links.csv",
    "text/csv"
)

# =========================================================
# VIEW ENTITY MEMORY
# =========================================================

with st.expander("🧠 University Mapping Memory"):
    st.json(entity_mapping)
```

## 📁 `pages/13_japan.py`

```python
import pandas as pd
import streamlit as st
from pathlib import Path
from rapidfuzz import fuzz
import unicodedata

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🏫 Japan School Dataset Merger",
    layout="wide"
)

st.title("🏫 Japan School / Scholarship Dataset Merger")
st.caption("Merge datasets using different School Name keys")

# =========================================================
# PATH CONFIG
# =========================================================

DATA_A = Path("data/japan_School_Search_Result-3.csv")
DATA_B = Path("data/japan_ScholarShip_Search_Result-3.csv")

KEY_A = "School Name"
KEY_B = "School Name / Organization Name"

OUTPUT_DIR = Path("data/merged")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

MERGED_OUTPUT = OUTPUT_DIR / "merged_dataset.csv"
MAPPING_OUTPUT = OUTPUT_DIR / "entity_mapping.csv"

# =========================================================
# SAFE CSV LOADER (CACHE SAFE)
# =========================================================

@st.cache_data
def load_csv_safe(path: Path):
    encodings = ["utf-8", "cp932", "shift_jis", "latin1"]
    seps = [",", ";", "\t"]

    for enc in encodings:
        for sep in seps:
            try:
                df = pd.read_csv(path, encoding=enc, sep=sep)
                if df.shape[1] > 1:
                    df.columns = df.columns.str.strip()
                    return df, enc, sep
            except Exception:
                pass

    return None, None, None


# =========================================================
# NORMALIZATION
# =========================================================

def normalize_text(text) -> str:
    if pd.isna(text):
        return ""

    text = str(text)
    text = unicodedata.normalize("NFKC", text)
    text = text.lower().strip()

    replacements = {
        "&": "and",
        "　": " ",
        ".": "",
        ",": "",
        "株式会社": "",
        "学校法人": "",
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    return " ".join(text.split())


# =========================================================
# FUZZY MATCH ENGINE
# =========================================================

def build_fuzzy_matches(left_df, right_df, threshold=85):
    results = []
    right_names = right_df["__norm__"].tolist()

    for li, lrow in left_df.iterrows():
        lname = lrow["__norm__"]

        best_score = 0
        best_idx = None

        for ri, rname in enumerate(right_names):
            score = fuzz.token_sort_ratio(lname, rname)
            if score > best_score:
                best_score = score
                best_idx = ri

        if best_score >= threshold and best_idx is not None:
            results.append({
                "left_index": li,
                "right_index": best_idx,
                "left_name": left_df.loc[li, KEY_A],
                "right_name": right_df.loc[best_idx, KEY_B],
                "score": int(best_score),
                "approved": False
            })

    return pd.DataFrame(results)


# =========================================================
# LOAD DATA
# =========================================================

if not DATA_A.exists() or not DATA_B.exists():
    st.error("❌ Input CSV files not found in data/")
    st.stop()

df_a, enc_a, sep_a = load_csv_safe(DATA_A)
df_b, enc_b, sep_b = load_csv_safe(DATA_B)

if df_a is None or df_b is None:
    st.error("❌ Failed to load one or both CSV files.")
    st.stop()

st.success(f"Dataset A loaded | encoding={enc_a} | sep='{sep_a}'")
st.success(f"Dataset B loaded | encoding={enc_b} | sep='{sep_b}'")

if KEY_A not in df_a.columns or KEY_B not in df_b.columns:
    st.error("❌ Key columns not found.")
    st.write("Dataset A columns:", df_a.columns.tolist())
    st.write("Dataset B columns:", df_b.columns.tolist())
    st.stop()

# =========================================================
# PREVIEW
# =========================================================

st.subheader("📄 Dataset Preview")

c1, c2 = st.columns(2)

with c1:
    st.markdown("### Dataset A — School Search")
    st.dataframe(df_a[[KEY_A]].head(30), use_container_width=True)

with c2:
    st.markdown("### Dataset B — Scholarship Search")
    st.dataframe(df_b[[KEY_B]].head(30), use_container_width=True)

# =========================================================
# NORMALIZE KEYS
# =========================================================

df_a["__norm__"] = df_a[KEY_A].apply(normalize_text)
df_b["__norm__"] = df_b[KEY_B].apply(normalize_text)

# =========================================================
# EXACT MATCH
# =========================================================

st.divider()
st.subheader("✅ Exact Matches")

exact_matches = pd.merge(
    df_a,
    df_b,
    on="__norm__",
    how="inner"
)

st.success(f"Exact matches found: {len(exact_matches)}")

if not exact_matches.empty:
    display_cols = [KEY_A, KEY_B]
    st.dataframe(
        exact_matches[display_cols].head(100),
        use_container_width=True
    )

# =========================================================
# FUZZY MATCH UI
# =========================================================

st.divider()
st.subheader("🤖 Fuzzy Matching Review")

threshold = st.slider("Similarity Threshold", 60, 100, 85)

if st.button("🔍 Generate Fuzzy Matches"):
    with st.spinner("Computing fuzzy matches..."):
        fuzzy_df = build_fuzzy_matches(df_a, df_b, threshold)

    if fuzzy_df.empty:
        st.warning("No fuzzy matches found.")
    else:
        st.session_state["fuzzy_df"] = fuzzy_df

# Editable review table
if "fuzzy_df" in st.session_state:
    st.caption("✔️ Tick approved matches")

    edited_df = st.data_editor(
        st.session_state["fuzzy_df"],
        use_container_width=True,
        num_rows="dynamic",
        column_config={
            "approved": st.column_config.CheckboxColumn("Approve"),
            "score": st.column_config.NumberColumn("Score"),
        }
    )

    st.session_state["fuzzy_df"] = edited_df

# =========================================================
# MERGE + SAVE
# =========================================================

st.divider()
st.subheader("💾 Build & Save Merge")

if st.button("✅ Build Merge Files"):

    approved_fuzzy = (
        st.session_state.get("fuzzy_df", pd.DataFrame())
        .query("approved == True")
        if "fuzzy_df" in st.session_state else pd.DataFrame()
    )

    # -----------------------
    # Build mapping table
    # -----------------------

    mapping_rows = []

    # Exact matches
    for _, r in exact_matches.iterrows():
        mapping_rows.append({
            "left_name": r[KEY_A],
            "right_name": r[KEY_B],
            "method": "exact",
            "score": 100
        })

    # Approved fuzzy matches
    for _, r in approved_fuzzy.iterrows():
        mapping_rows.append({
            "left_name": r["left_name"],
            "right_name": r["right_name"],
            "method": "fuzzy",
            "score": r["score"]
        })

    if not mapping_rows:
        st.warning("⚠️ No approved matches to merge.")
        st.stop()

    mapping_df = pd.DataFrame(mapping_rows)

    # -----------------------
    # Build merged dataset
    # -----------------------

    merged_rows = []

    for _, m in mapping_df.iterrows():
        a_rows = df_a[df_a[KEY_A] == m["left_name"]]
        b_rows = df_b[df_b[KEY_B] == m["right_name"]]

        for _, a in a_rows.iterrows():
            for _, b in b_rows.iterrows():
                row = {
                    "match_method": m["method"],
                    "match_score": m["score"],
                }

                for col in df_a.columns:
                    if col != "__norm__":
                        row[f"A_{col}"] = a[col]

                for col in df_b.columns:
                    if col != "__norm__":
                        row[f"B_{col}"] = b[col]

                merged_rows.append(row)

    merged_df = pd.DataFrame(merged_rows)

    # -----------------------
    # Save outputs
    # -----------------------

    merged_df.to_csv(MERGED_OUTPUT, index=False, encoding="utf-8-sig")
    mapping_df.to_csv(MAPPING_OUTPUT, index=False, encoding="utf-8-sig")

    st.success("🎉 Merge completed successfully!")
    st.info(f"""
Saved files:
• {MERGED_OUTPUT}
• {MAPPING_OUTPUT}
""")

    st.subheader("📊 Merged Preview")
    st.dataframe(merged_df.head(100), use_container_width=True)


# import pandas as pd
# import streamlit as st
# from pathlib import Path
# from rapidfuzz import fuzz

# # =========================================================
# # CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="🏫 School Dataset Merger",
#     layout="wide"
# )

# DATA_A = Path("data/japan_School_Search_Result-3.csv")
# DATA_B = Path("data/japan_ScholarShip_Search_Result-3.csv")

# OUTPUT_DIR = Path("data/merged")
# OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# MERGED_OUTPUT = OUTPUT_DIR / "merged_dataset.csv"
# MAPPING_OUTPUT = OUTPUT_DIR / "entity_mapping.csv"

# KEY_COL = "School Name / Organization Name"

# # =========================================================
# # HELPERS
# # =========================================================

# def normalize_name(x: str) -> str:
#     if pd.isna(x):
#         return ""
#     return (
#         str(x)
#         .lower()
#         .strip()
#         .replace("&", "and")
#         .replace(".", "")
#         .replace(",", "")
#     )


# @st.cache_data
# def load_csv(path: Path):
#     return pd.read_csv(path)


# def build_fuzzy_matches(left_df, right_df, threshold=85):
#     """
#     Generate candidate fuzzy matches.
#     """
#     matches = []

#     right_names = right_df["__norm__"].tolist()

#     for i, row in left_df.iterrows():
#         name = row["__norm__"]
#         best_score = 0
#         best_match = None
#         best_index = None

#         for j, rname in enumerate(right_names):
#             score = fuzz.token_sort_ratio(name, rname)
#             if score > best_score:
#                 best_score = score
#                 best_match = rname
#                 best_index = j

#         if best_score >= threshold:
#             matches.append({
#                 "left_index": i,
#                 "right_index": best_index,
#                 "left_name": left_df.loc[i, KEY_COL],
#                 "right_name": right_df.loc[best_index, KEY_COL],
#                 "score": best_score,
#                 "approved": False
#             })

#     return pd.DataFrame(matches)


# # =========================================================
# # UI
# # =========================================================

# st.title("🏫 Dataset Merger — School / Organization Name")
# st.caption("Merge School Search and Scholarship Search datasets using exact + fuzzy matching")

# # =========================================================
# # LOAD DATA
# # =========================================================

# if not DATA_A.exists() or not DATA_B.exists():
#     st.error("❌ One or both input CSV files not found.")
#     st.stop()

# df_a = load_csv(DATA_A)
# df_b = load_csv(DATA_B)

# st.subheader("📄 Input Preview")

# c1, c2 = st.columns(2)
# with c1:
#     st.markdown("### Dataset A — School Search")
#     st.dataframe(df_a.head(20), use_container_width=True)

# with c2:
#     st.markdown("### Dataset B — Scholarship Search")
#     st.dataframe(df_b.head(20), use_container_width=True)

# # =========================================================
# # NORMALIZATION
# # =========================================================

# df_a["__norm__"] = df_a[KEY_COL].apply(normalize_name)
# df_b["__norm__"] = df_b[KEY_COL].apply(normalize_name)

# # =========================================================
# # EXACT MATCH
# # =========================================================

# st.divider()
# st.subheader("✅ Exact Matches")

# exact_matches = pd.merge(
#     df_a,
#     df_b,
#     on="__norm__",
#     how="inner",
#     suffixes=("_A", "_B")
# )

# st.success(f"Found {len(exact_matches)} exact matches")
# st.dataframe(exact_matches[[f"{KEY_COL}_A", f"{KEY_COL}_B"]].head(50),
#              use_container_width=True)

# # =========================================================
# # FUZZY MATCH
# # =========================================================

# st.divider()
# st.subheader("🤖 Fuzzy Matches Review")

# threshold = st.slider("Fuzzy similarity threshold", 60, 100, 85)

# if st.button("🔍 Generate Fuzzy Matches"):
#     fuzzy_df = build_fuzzy_matches(df_a, df_b, threshold)

#     if fuzzy_df.empty:
#         st.warning("No fuzzy matches found.")
#         st.stop()

#     st.session_state["fuzzy_df"] = fuzzy_df

# if "fuzzy_df" in st.session_state:
#     fuzzy_df = st.session_state["fuzzy_df"]

#     st.caption("Tick approved matches")

#     edited_df = st.data_editor(
#         fuzzy_df,
#         use_container_width=True,
#         num_rows="dynamic",
#         column_config={
#             "approved": st.column_config.CheckboxColumn("Approve Match"),
#             "score": st.column_config.NumberColumn("Similarity", format="%.0f")
#         }
#     )

#     st.session_state["fuzzy_df"] = edited_df

# # =========================================================
# # MERGE + SAVE
# # =========================================================

# st.divider()
# st.subheader("💾 Save Merged Dataset")

# if st.button("✅ Build & Save Merge"):
#     approved = st.session_state.get("fuzzy_df", pd.DataFrame())
#     approved = approved[approved["approved"] == True]

#     # Build mapping table
#     mapping_rows = []

#     # Exact mappings
#     for _, row in exact_matches.iterrows():
#         mapping_rows.append({
#             "left_name": row[f"{KEY_COL}_A"],
#             "right_name": row[f"{KEY_COL}_B"],
#             "method": "exact",
#             "score": 100
#         })

#     # Fuzzy mappings
#     for _, row in approved.iterrows():
#         mapping_rows.append({
#             "left_name": row["left_name"],
#             "right_name": row["right_name"],
#             "method": "fuzzy",
#             "score": row["score"]
#         })

#     mapping_df = pd.DataFrame(mapping_rows)

#     # Merge using mapping
#     merged_rows = []

#     for _, m in mapping_df.iterrows():
#         a_rows = df_a[df_a[KEY_COL] == m["left_name"]]
#         b_rows = df_b[df_b[KEY_COL] == m["right_name"]]

#         for _, a in a_rows.iterrows():
#             for _, b in b_rows.iterrows():
#                 merged = {
#                     "match_method": m["method"],
#                     "match_score": m["score"],
#                     **{f"A_{k}": a[k] for k in df_a.columns if k != "__norm__"},
#                     **{f"B_{k}": b[k] for k in df_b.columns if k != "__norm__"},
#                 }
#                 merged_rows.append(merged)

#     merged_df = pd.DataFrame(merged_rows)

#     # Save
#     merged_df.to_csv(MERGED_OUTPUT, index=False)
#     mapping_df.to_csv(MAPPING_OUTPUT, index=False)

#     st.success("🎉 Merge completed successfully!")
#     st.info(f"Saved:\n• {MERGED_OUTPUT}\n• {MAPPING_OUTPUT}")

#     st.markdown("### 📊 Merged Preview")
#     st.dataframe(merged_df.head(50), use_container_width=True)
```

## 📁 `pages/1_🧩_HTML_to_JSON.py`

```python
import streamlit as st
from pathlib import Path
import json
import time
from datetime import datetime
import importlib

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Bulk Admissions HTML → JSON",
    layout="wide"
)

st.title("📦 Bulk Admissions HTML → JSON")
st.caption("Only processes HTML files under /admissions/ folders.")

# =========================================================
# PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

HTML_ROOTS = [
    BASE_DIR / "html_samples" # "scraped_html"
]

OUTPUT_DIR = BASE_DIR / "json_outputs"
DATA_DIR = BASE_DIR / "data"
REGISTRY_PATH = DATA_DIR / "registry.json"

OUTPUT_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

# =========================================================
# SETTINGS
# =========================================================

INCLUDE_PATH_KEYWORD = "/admissions/"
EXTRACTOR_PATH = "extractors.extractor_bigfuture"

# =========================================================
# LOAD EXTRACTOR
# =========================================================

def load_extractor(path: str):
    module = importlib.import_module(path)
    return module.extract

extract = load_extractor(EXTRACTOR_PATH)

# =========================================================
# HELPERS
# =========================================================

def discover_html_files():
    """
    Recursively scan scraped_html but only include /admissions/ pages.
    """
    files = []

    for root in HTML_ROOTS:
        if not root.exists():
            continue

        for path in root.rglob("*.html"):
            if INCLUDE_PATH_KEYWORD not in path.as_posix():
                continue
            files.append(path)

    return sorted(files)


def make_safe_json_name(path: Path):
    """
    Prevent filename collisions by embedding path structure.
    """
    relative = path.relative_to(BASE_DIR)
    safe = "__".join(relative.parts)
    return safe.replace(".html", ".json")


def extract_university_slug(path: Path):
    """
    Extract university name from:
    scraped_html/<university>/...
    """
    try:
        return path.relative_to(BASE_DIR / "scraped_html").parts[0]
    except Exception:
        return None


def save_json(filename: str, data: dict):
    path = OUTPUT_DIR / filename
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return path


def update_registry(entries):
    registry = {
        "version": "1.0",
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "entries": entries
    }

    with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
        json.dump(registry, f, indent=2, ensure_ascii=False)

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.header("📂 Admissions HTML Selector")

html_files = discover_html_files()

selected_files = st.sidebar.multiselect(
    "Select admissions HTML files",
    html_files,
    default=html_files,
    format_func=lambda p: p.relative_to(BASE_DIR).as_posix()
)

# =========================================================
# MAIN
# =========================================================

run = st.button("🚀 Run Bulk Extraction")

if run:

    if not selected_files:
        st.warning("No HTML files selected.")
        st.stop()

    progress = st.progress(0)
    status_table = []
    preview_data = {}
    registry_entries = []

    total = len(selected_files)

    for idx, path in enumerate(selected_files, start=1):

        try:
            html = path.read_text(encoding="utf-8")
            data = extract(html)

            json_name = make_safe_json_name(path)
            save_json(json_name, data)

            status = "success"
            error = ""

            preview_data[json_name] = data

        except Exception as e:
            status = "failed"
            error = str(e)

        registry_entries.append({
            "id": path.stem,
            "university": extract_university_slug(path),
            "html_source": path.relative_to(BASE_DIR).as_posix(),
            "json_output": f"{OUTPUT_DIR.name}/{json_name}",
            "extractor": EXTRACTOR_PATH,
            "status": status
        })

        status_table.append({
            "file": path.name,
            "status": status,
            "error": error
        })

        progress.progress(idx / total)
        time.sleep(0.05)

    # -------------------------
    # Save registry
    # -------------------------
    update_registry(registry_entries)

    # -------------------------
    # UI
    # -------------------------
    st.success(f"🎉 Processed {total} admissions pages.")

    st.subheader("📊 Batch Status")
    st.dataframe(status_table, use_container_width=True)

    st.subheader("🧾 JSON Preview")

    selected_preview = st.selectbox(
        "Select JSON file",
        list(preview_data.keys())
    )

    if selected_preview:
        st.json(preview_data[selected_preview])

    st.info(f"📘 Registry updated → {REGISTRY_PATH}")


# import streamlit as st
# from pathlib import Path
# import json
# import time

# from extractor import extract

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="Bulk HTML → JSON Converter",
#     layout="wide"
# )

# st.title("📦 Bulk HTML → JSON Converter")
# st.caption("Batch convert multiple HTML files into structured JSON.")

# # =========================================================
# # PATHS
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parent.parent
# HTML_DIR = BASE_DIR / "html_samples"
# OUTPUT_DIR = BASE_DIR / "json_outputs"
# OUTPUT_DIR.mkdir(exist_ok=True)

# # =========================================================
# # HELPERS
# # =========================================================

# def load_html_files():
#     if not HTML_DIR.exists():
#         return []
#     return sorted([f.name for f in HTML_DIR.glob("*.html")])


# def save_json(filename: str, data: dict):
#     path = OUTPUT_DIR / filename
#     with open(path, "w", encoding="utf-8") as f:
#         json.dump(data, f, indent=2, ensure_ascii=False)
#     return path


# # =========================================================
# # SIDEBAR — INPUT MODE
# # =========================================================

# st.sidebar.header("📂 Input Source")

# source_mode = st.sidebar.radio(
#     "Select Input Mode",
#     ["Sample Folder", "Upload Files"]
# )

# selected_files = []
# uploaded_files = []

# # -------------------------
# # Sample folder mode
# # -------------------------
# if source_mode == "Sample Folder":
#     html_files = load_html_files()

#     selected_files = st.sidebar.multiselect(
#         "Select HTML files",
#         html_files,
#         default=html_files
#     )

# # -------------------------
# # Upload mode
# # -------------------------
# else:
#     uploaded_files = st.sidebar.file_uploader(
#         "Upload multiple HTML files",
#         type=["html", "htm"],
#         accept_multiple_files=True
#     )

# # =========================================================
# # MAIN
# # =========================================================

# run = st.button("🚀 Run Bulk Extraction")

# if run:

#     # -------------------------
#     # Build processing list
#     # -------------------------
#     jobs = []

#     if source_mode == "Sample Folder":
#         for name in selected_files:
#             path = HTML_DIR / name
#             jobs.append({
#                 "name": name,
#                 "html": path.read_text(encoding="utf-8")
#             })

#     else:
#         for file in uploaded_files:
#             jobs.append({
#                 "name": file.name,
#                 "html": file.read().decode("utf-8")
#             })

#     if not jobs:
#         st.warning("No files selected.")
#         st.stop()

#     # -------------------------
#     # UI elements
#     # -------------------------
#     progress = st.progress(0)
#     status_table = []
#     results = {}

#     total = len(jobs)

#     # -------------------------
#     # Batch loop
#     # -------------------------
#     for idx, job in enumerate(jobs, start=1):

#         filename = job["name"]
#         html = job["html"]

#         try:
#             data = extract(html)
#             json_name = Path(filename).stem + ".json"
#             output_path = save_json(json_name, data)

#             status = "✅ Success"
#             error = ""

#             results[json_name] = data

#         except Exception as e:
#             status = "❌ Failed"
#             error = str(e)

#         status_table.append({
#             "file": filename,
#             "status": status,
#             "error": error
#         })

#         progress.progress(idx / total)
#         time.sleep(0.05)

#     # -------------------------
#     # Results UI
#     # -------------------------
#     st.success(f"🎉 Completed processing {total} files.")

#     st.subheader("📊 Batch Status")
#     st.dataframe(status_table, use_container_width=True)

#     st.subheader("🧾 Preview Extracted JSON")

#     selected_preview = st.selectbox(
#         "Select JSON to preview",
#         list(results.keys())
#     )

#     if selected_preview:
#         st.json(results[selected_preview])

#     st.info(f"💾 All JSON files saved in: {OUTPUT_DIR}")


# import streamlit as st
# from pathlib import Path
# import json

# from extractor import extract

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="HTML → JSON Converter",
#     layout="wide"
# )

# st.title("🧩 HTML → JSON Converter")
# st.caption("Convert HTML files into structured JSON using your extractor.")

# # =========================================================
# # PATHS
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parent.parent
# HTML_DIR = BASE_DIR / "html_samples"
# OUTPUT_DIR = BASE_DIR / "json_outputs"
# OUTPUT_DIR.mkdir(exist_ok=True)

# # =========================================================
# # HELPERS
# # =========================================================

# def load_html_files():
#     if not HTML_DIR.exists():
#         return []
#     return sorted([f.name for f in HTML_DIR.glob("*.html")])


# def save_json(filename: str, data: dict):
#     path = OUTPUT_DIR / filename
#     with open(path, "w", encoding="utf-8") as f:
#         json.dump(data, f, indent=2, ensure_ascii=False)
#     return path


# # =========================================================
# # SIDEBAR
# # =========================================================

# st.sidebar.header("📂 Input Source")

# html_files = load_html_files()

# source_mode = st.sidebar.radio(
#     "Select Input Mode",
#     ["Sample File", "Upload File"]
# )

# html_content = None
# selected_name = None

# # -------------------------
# # Sample file mode
# # -------------------------
# if source_mode == "Sample File":
#     selected_name = st.sidebar.selectbox(
#         "Choose HTML file",
#         html_files
#     )

#     if selected_name:
#         path = HTML_DIR / selected_name
#         html_content = path.read_text(encoding="utf-8")

# # -------------------------
# # Upload mode
# # -------------------------
# else:
#     uploaded = st.sidebar.file_uploader(
#         "Upload HTML file",
#         type=["html", "htm"]
#     )

#     if uploaded:
#         html_content = uploaded.read().decode("utf-8")
#         selected_name = uploaded.name


# # =========================================================
# # MAIN
# # =========================================================

# if html_content:

#     st.subheader("📄 HTML Preview")
#     with st.expander("Show raw HTML"):
#         st.code(html_content[:8000], language="html")

#     if st.button("🚀 Convert to JSON"):

#         with st.spinner("Extracting content..."):
#             result = extract(html_content)

#         st.success("✅ Extraction complete")

#         # -----------------------
#         # Display JSON
#         # -----------------------
#         st.subheader("🧾 Extracted JSON")
#         st.json(result)

#         # -----------------------
#         # Save JSON
#         # -----------------------
#         json_name = Path(selected_name).stem + ".json"
#         output_path = save_json(json_name, result)

#         st.info(f"💾 Saved to: {output_path}")

#         # -----------------------
#         # Download
#         # -----------------------
#         st.download_button(
#             label="⬇️ Download JSON",
#             data=json.dumps(result, indent=2, ensure_ascii=False),
#             file_name=json_name,
#             mime="application/json"
#         )

# else:
#     st.warning("Please select or upload an HTML file.")
```

## 📁 `pages/20_url_site_mapper.py`

```python
import json
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd
import streamlit as st
from rapidfuzz import process, fuzz

# =========================================================
# CONFIG
# =========================================================

LEFT_FILE = Path("data/mapping_url_scrapping.csv")
RIGHT_FILE = Path("data/University_Links.csv")
MAPPING_STORE = Path("data/url_site_mapping.json")

LEFT_KEY = "site"
RIGHT_KEY = "tablescraper-selected-row href"

TOP_K = 3

st.set_page_config(page_title="🔗 URL Site Mapper", layout="wide")
st.title("🔗 URL Site Mapping Dashboard")
st.caption("Match site domains with university URLs using fuzzy matching")

# =========================================================
# UTILITIES
# =========================================================

def normalize_url(text: str) -> str:
    """Normalize URLs and domains for matching."""
    if not isinstance(text, str):
        return ""

    text = text.strip().lower()

    if text.startswith("http"):
        try:
            parsed = urlparse(text)
            return parsed.netloc.replace("www.", "")
        except Exception:
            return text.replace("www.", "")
    else:
        return text.replace("www.", "")


def load_mapping():
    if MAPPING_STORE.exists():
        try:
            return json.loads(MAPPING_STORE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def save_mapping(mapping: dict):
    MAPPING_STORE.parent.mkdir(parents=True, exist_ok=True)
    MAPPING_STORE.write_text(
        json.dumps(mapping, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_data():
    left_df = pd.read_csv(LEFT_FILE)
    right_df = pd.read_csv(RIGHT_FILE)
    return left_df, right_df


try:
    left_df, right_df = load_data()
except Exception as e:
    st.error(f"Failed loading CSV files: {e}")
    st.stop()

mapping_store = load_mapping()

# =========================================================
# NORMALIZE KEYS
# =========================================================

left_df["_norm"] = left_df[LEFT_KEY].astype(str).apply(normalize_url)
right_df["_norm"] = right_df[RIGHT_KEY].astype(str).apply(normalize_url)

right_choices = right_df["_norm"].dropna().unique().tolist()

# =========================================================
# UI FILTERS
# =========================================================

st.sidebar.header("⚙️ Filters")
show_only_unmapped = st.sidebar.checkbox("Show only unmapped", value=True)
min_score = st.sidebar.slider("Minimum fuzzy score", 50, 100, 70)

# =========================================================
# BUILD MATCH CANDIDATES
# =========================================================

rows = []

for idx, row in left_df.iterrows():
    site = row[LEFT_KEY]
    norm_site = row["_norm"]

    if not norm_site or norm_site == "nan":
        continue

    already_mapped = norm_site in mapping_store

    if show_only_unmapped and already_mapped:
        continue

    matches = process.extract(
        norm_site,
        right_choices,
        scorer=fuzz.ratio,
        limit=TOP_K
    )

    matches = [m for m in matches if m[1] >= min_score]

    rows.append({
        "index": idx,
        "site": site,
        "norm_site": norm_site,
        "already_mapped": already_mapped,
        "matches": matches
    })

# =========================================================
# DISPLAY
# =========================================================

st.subheader("📋 Site Matching Review")

if not rows:
    st.success("✅ No remaining unmapped rows.")
    st.stop()

for item in rows:
    with st.expander(f"🌐 {item['site']}"):

        st.write(f"**Normalized:** `{item['norm_site']}`")

        if item["already_mapped"]:
            st.success(f"Already mapped → {mapping_store[item['norm_site']]}")
            continue

        if not item["matches"]:
            st.warning("No fuzzy matches found.")
            continue

        cols = st.columns([4, 2, 2, 2])

        with cols[0]:
            selected = st.radio(
                "Candidate Matches",
                options=[f"{m[0]}  (score={m[1]})" for m in item["matches"]],
                key=f"radio_{item['norm_site']}"
            )

        with cols[1]:
            approve = st.checkbox(
                "✅ Approve",
                key=f"approve_{item['norm_site']}"
            )

        with cols[2]:
            reject = st.checkbox(
                "❌ Reject",
                key=f"reject_{item['norm_site']}"
            )

        with cols[3]:
            if st.button("💾 Save", key=f"save_{item['norm_site']}"):

                if approve:
                    selected_norm = selected.split("(score=")[0].strip()

                    mapping_store[item["norm_site"]] = selected_norm
                    save_mapping(mapping_store)

                    st.success("Saved mapping ✅")
                    st.experimental_rerun()

                elif reject:
                    mapping_store[item["norm_site"]] = None
                    save_mapping(mapping_store)

                    st.info("Marked as rejected 🚫")
                    st.experimental_rerun()

                else:
                    st.warning("Please approve or reject first.")

# =========================================================
# EXPORT MERGED DATA
# =========================================================

st.divider()
st.subheader("📤 Export Merged Mapping")

if st.button("Generate merged CSV"):

    merged_rows = []

    for norm_site, matched_norm in mapping_store.items():
        if not matched_norm:
            continue

        left_row = left_df[left_df["_norm"] == norm_site].iloc[0]
        right_row = right_df[right_df["_norm"] == matched_norm].iloc[0]

        merged_rows.append({
            "site": left_row[LEFT_KEY],
            "matched_href": right_row[RIGHT_KEY],
            "matched_label": right_row.get("tablescraper-selected-row 2", ""),
            "normalized_site": norm_site,
            "normalized_match": matched_norm,
        })

    merged_df = pd.DataFrame(merged_rows)

    export_path = Path("data/site_url_merged.csv")
    merged_df.to_csv(export_path, index=False)

    st.success(f"Exported → {export_path}")
    st.dataframe(merged_df, use_container_width=True)
```

## 📁 `pages/2_🧬_JSON_Schema_Builder.py`

```python
import streamlit as st
import json
from pathlib import Path
from genson import SchemaBuilder
from jsonschema import validate, ValidationError
from datetime import datetime

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="🧬 JSON Schema Builder",
    layout="wide"
)

st.title("🧬 JSON Schema Builder & Validator")
st.caption("Infer → Refine → Validate → Register")

# =====================================================
# PATHS
# =====================================================

SCHEMA_DIR = Path("schemas")
SCHEMA_DIR.mkdir(exist_ok=True)

REGISTRY_PATH = Path("data/registry.json")
REGISTRY_PATH.parent.mkdir(exist_ok=True)

# =====================================================
# REGISTRY UTILITIES
# =====================================================

def load_registry():
    if REGISTRY_PATH.exists():
        return json.loads(REGISTRY_PATH.read_text())
    return {}

def save_registry(registry: dict):
    REGISTRY_PATH.write_text(json.dumps(registry, indent=2))

# =====================================================
# SESSION STATE
# =====================================================

if "json_data" not in st.session_state:
    st.session_state.json_data = None

if "schema" not in st.session_state:
    st.session_state.schema = None

# =====================================================
# INPUT PANEL
# =====================================================

left, right = st.columns(2)

with left:
    st.subheader("📥 Input JSON")

    uploaded = st.file_uploader(
        "Upload JSON file",
        type=["json"]
    )

    json_text = st.text_area(
        "Or paste JSON here",
        height=350,
        placeholder="Paste JSON payload here..."
    )

    if st.button("🔍 Load JSON"):
        try:
            if uploaded:
                st.session_state.json_data = json.load(uploaded)
            else:
                st.session_state.json_data = json.loads(json_text)

            st.success("✅ JSON loaded successfully")

        except Exception as e:
            st.error(f"❌ Invalid JSON: {e}")
            st.session_state.json_data = None

# =====================================================
# SCHEMA GENERATION
# =====================================================

with right:
    st.subheader("🧱 Schema Actions")

    if st.session_state.json_data:
        if st.button("⚙️ Generate Schema"):
            builder = SchemaBuilder()
            builder.add_object(st.session_state.json_data)

            schema = builder.to_schema()
            schema["$schema"] = "http://json-schema.org/draft-07/schema#"
            schema["title"] = "Auto-generated schema"

            st.session_state.schema = schema
            st.success("✅ Schema generated")

# =====================================================
# JSON PREVIEW
# =====================================================

if st.session_state.json_data:
    st.divider()
    st.subheader("📦 JSON Preview")

    with st.expander("View JSON"):
        st.json(st.session_state.json_data)

# =====================================================
# SCHEMA EDITOR
# =====================================================

if st.session_state.schema:
    st.divider()
    st.subheader("🧬 Schema Editor")

    schema_text = st.text_area(
        "Edit schema (JSON Schema Draft-07)",
        value=json.dumps(st.session_state.schema, indent=2),
        height=500
    )

    col1, col2, col3, col4 = st.columns(4)

    # -----------------------------------
    # Update Schema
    # -----------------------------------

    with col1:
        if st.button("💾 Update Schema"):
            try:
                st.session_state.schema = json.loads(schema_text)
                st.success("Schema updated")
            except Exception as e:
                st.error(f"Invalid JSON: {e}")

    # -----------------------------------
    # Validate JSON
    # -----------------------------------

    with col2:
        if st.button("✅ Validate JSON"):
            try:
                validate(
                    instance=st.session_state.json_data,
                    schema=st.session_state.schema
                )
                st.success("🎉 JSON is valid against schema")

            except ValidationError as e:
                st.error("❌ Validation failed")
                st.code(str(e))

    # -----------------------------------
    # Export Schema
    # -----------------------------------

    with col3:
        schema_name = st.text_input(
            "Schema filename",
            value="bigfuture.schema.json"
        )

        if st.button("📤 Export Schema"):
            path = SCHEMA_DIR / schema_name
            path.write_text(json.dumps(st.session_state.schema, indent=2))
            st.success(f"Saved → {path.resolve()}")

    # -----------------------------------
    # Register Schema
    # -----------------------------------

    with col4:
        if st.button("📚 Register Schema"):
            registry = load_registry()

            registry[schema_name] = {
                "file": f"schemas/{schema_name}",
                "title": st.session_state.schema.get("title"),
                "version": st.session_state.schema.get("version", "1.0"),
                "registered_at": datetime.utcnow().isoformat()
            }

            save_registry(registry)
            st.success("✅ Schema registered")

# =====================================================
# REGISTRY VIEWER
# =====================================================

st.divider()
st.subheader("📊 Registered Schemas")

registry = load_registry()

if registry:
    st.json(registry)
else:
    st.info("No schemas registered yet.")

# =====================================================
# HELP
# =====================================================

with st.expander("ℹ️ Best Practices"):
    st.markdown("""
### ✔️ Schema Hardening

After generation, add:


"required": ["source", "schema_version", "collegeData"]

"minimum": 0

"enum": ["small", "medium", "large"]

"format": "date-time"


### ✔️ Versioning Strategy

Use semantic versions:

1.0 → structural freeze
1.1 → optional fields added
2.0 → breaking changes

### ✔️ Pipeline Integration

Use this schema for:

* Scraper validation
* ETL gatekeeping
* Spark ingestion
* API contracts
  """)
```

## 📁 `pages/3_Table.py`

```python
import streamlit as st
from pathlib import Path
import json
import pandas as pd

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="JSON → Relational Tables",
    layout="wide"
)

st.title("📚 JSON → Relational Tables")
st.caption("Normalize structured college JSON into relational tables.")

# =========================================================
# PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent
JSON_DIR = BASE_DIR / "json_outputs"

# =========================================================
# HELPERS
# =========================================================

def load_json_files():
    return sorted(JSON_DIR.glob("*.json"))


def safe_get(obj, *keys):
    cur = obj
    for k in keys:
        if not isinstance(cur, dict):
            return None
        cur = cur.get(k)
    return cur


# =========================================================
# NORMALIZERS
# =========================================================

def build_colleges_table(files):
    rows = []

    for path in files:
        data = json.loads(path.read_text())

        cd = data.get("collegeData", {})

        row = {
            "file": path.name,
            "orgId": cd.get("orgId"),
            "name": cd.get("name"),
            "city": cd.get("city"),
            "state": cd.get("state"),
            "zipCode": cd.get("zipCode"),
            "schoolSetting": cd.get("schoolSetting"),
            "schoolSize": cd.get("schoolSize"),

            # Admissions metrics
            "acceptanceRate": safe_get(cd, "admissions_metrics", "acceptanceRate"),
            "totalApplicants": safe_get(cd, "admissions_metrics", "totalApplicants"),
            "rsatMath25": safe_get(cd, "admissions_metrics", "rsatMathScore25thPercentile"),
            "rsatMath75": safe_get(cd, "admissions_metrics", "rsatMathScore75thPercentile"),
            "act25": safe_get(cd, "admissions_metrics", "actCompositeScore25thPercentile"),
            "act75": safe_get(cd, "admissions_metrics", "actCompositeScore75thPercentile"),

            # Financials
            "inStateTuition": safe_get(cd, "financials", "inStateTuition"),
            "outOfStateTuition": safe_get(cd, "financials", "outOfStateTuition"),
            "averageAidAwarded": safe_get(cd, "financials", "averageAidAwarded"),
            "graduationDebt": safe_get(cd, "financials", "graduationDebt"),
            "averageHousingCost": safe_get(cd, "financials", "averageHousingCost"),

            # Student body
            "totalUndergraduates": safe_get(cd, "studentBody", "totalUndergraduates"),
            "hispanicPercent": safe_get(cd, "studentBody", "hispanicPercent"),
            "whitePercent": safe_get(cd, "studentBody", "whitePercent"),
            "asianPercent": safe_get(cd, "studentBody", "asianPercent"),

            # Meta
            "extracted_at": safe_get(data, "_meta", "extracted_at"),
            "missing_fields": ",".join(safe_get(data, "_meta", "missing_fields") or [])
        }

        rows.append(row)

    return pd.DataFrame(rows)


def build_majors_table(files):
    rows = []

    for path in files:
        data = json.loads(path.read_text())
        cd = data.get("collegeData", {})

        for major in cd.get("collegeMajors", []):
            rows.append({
                "orgId": cd.get("orgId"),
                "college_name": cd.get("name"),
                "major_name": major.get("name"),
                "cipCode": major.get("cipCode"),
                "cipDefinition": major.get("cipDefinition"),
            })

    return pd.DataFrame(rows)


def build_ap_table(files):
    rows = []

    for path in files:
        data = json.loads(path.read_text())
        cd = data.get("collegeData", {})

        for exam in cd.get("apExamTypes", []):
            exam_type = exam.get("examType")

            for rule in exam.get("values", []):
                rows.append({
                    "orgId": cd.get("orgId"),
                    "college_name": cd.get("name"),
                    "examType": exam_type,
                    "minScore": rule.get("apcpMinScoreRequired"),
                    "creditsAwarded": rule.get("apcpCreditsAwarded"),
                    "courseEquivalent": rule.get("apcpCourseEquivalent"),
                    "schoolMajor": rule.get("apcpSchoolMajor"),
                    "creditUsedFor": rule.get("apcpCreditUsedFor"),
                })

    return pd.DataFrame(rows)


def build_sports_table(files):
    rows = []

    for path in files:
        data = json.loads(path.read_text())
        cd = data.get("collegeData", {})

        for sport in cd.get("studentSports", []):
            rows.append({
                "orgId": cd.get("orgId"),
                "college_name": cd.get("name"),
                "sport": sport.get("sportDescription"),
                "gender": sport.get("genderDescription"),
                "type": sport.get("sportTypeDescription"),
            })

    return pd.DataFrame(rows)

# =========================================================
# LOAD DATA
# =========================================================

json_files = load_json_files()

if not json_files:
    st.warning("No JSON files found in json_outputs/")
    st.stop()

# =========================================================
# BUILD TABLES
# =========================================================

colleges_df = build_colleges_table(json_files)
majors_df = build_majors_table(json_files)
ap_df = build_ap_table(json_files)
sports_df = build_sports_table(json_files)

# =========================================================
# UI
# =========================================================

tab1, tab2, tab3, tab4 = st.tabs([
    "🏫 Colleges",
    "🎓 Majors",
    "📘 AP Credit Rules",
    "🏅 Sports"
])

# ------------------------
# Colleges
# ------------------------
with tab1:
    st.subheader("🏫 Colleges Table")
    st.dataframe(colleges_df, use_container_width=True)

    st.download_button(
        "⬇️ Download Colleges CSV",
        colleges_df.to_csv(index=False).encode("utf-8"),
        "colleges.csv",
        "text/csv"
    )

# ------------------------
# Majors
# ------------------------
with tab2:
    st.subheader("🎓 Majors Table")
    st.dataframe(majors_df, use_container_width=True)

    st.download_button(
        "⬇️ Download Majors CSV",
        majors_df.to_csv(index=False).encode("utf-8"),
        "majors.csv",
        "text/csv"
    )

# ------------------------
# AP
# ------------------------
with tab3:
    st.subheader("📘 AP Credit Rules")
    st.dataframe(ap_df, use_container_width=True)

    st.download_button(
        "⬇️ Download AP CSV",
        ap_df.to_csv(index=False).encode("utf-8"),
        "ap_rules.csv",
        "text/csv"
    )

# ------------------------
# Sports
# ------------------------
with tab4:
    st.subheader("🏅 Sports")
    st.dataframe(sports_df, use_container_width=True)

    st.download_button(
        "⬇️ Download Sports CSV",
        sports_df.to_csv(index=False).encode("utf-8"),
        "sports.csv",
        "text/csv"
    )


# import streamlit as st
# from pathlib import Path
# import json
# import pandas as pd

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="JSON Table Viewer",
#     layout="wide"
# )

# st.title("📊 JSON → Table Viewer")
# st.caption("Aggregate extracted JSON files into a searchable table.")

# # =========================================================
# # PATHS
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parent.parent
# JSON_DIR = BASE_DIR / "json_outputs"

# # =========================================================
# # HELPERS
# # =========================================================

# def safe_get(obj, *keys):
#     """
#     Safely navigate nested dictionaries.
#     """
#     cur = obj
#     for k in keys:
#         if not isinstance(cur, dict):
#             return None
#         cur = cur.get(k)
#     return cur


# def extract_row(json_path: Path):
#     """
#     Convert one JSON file into a flat table row.
#     """
#     try:
#         data = json.loads(json_path.read_text(encoding="utf-8"))
#     except Exception as e:
#         return {
#             "file": json_path.name,
#             "error": str(e)
#         }

#     return {
#         "file": json_path.name,
#         "title": data.get("title"),

#         # --------------------
#         # College info
#         # --------------------
#         "college_name": safe_get(data, "college", "name"),
#         "city": safe_get(data, "college", "city"),
#         "state": safe_get(data, "college", "state"),

#         # --------------------
#         # Admissions
#         # --------------------
#         "acceptance_rate": safe_get(data, "admissions", "acceptance_rate"),
#         "application_deadline": safe_get(data, "admissions", "deadline"),

#         # --------------------
#         # Scores
#         # --------------------
#         "sat_range": safe_get(data, "scores", "sat"),
#         "act_range": safe_get(data, "scores", "act"),

#         # --------------------
#         # Optional: university slug from filename
#         # --------------------
#         "university_slug": json_path.stem.split("__")[1]
#         if "__" in json_path.stem else json_path.stem,
#     }


# def load_table():
#     rows = []

#     if not JSON_DIR.exists():
#         return pd.DataFrame()

#     for path in sorted(JSON_DIR.glob("*.json")):
#         rows.append(extract_row(path))

#     return pd.DataFrame(rows)


# # =========================================================
# # LOAD DATA
# # =========================================================

# df = load_table()

# if df.empty:
#     st.warning("No JSON files found in json_outputs/")
#     st.stop()

# # =========================================================
# # FILTER UI
# # =========================================================

# st.subheader("🔍 Filters")

# col1, col2, col3 = st.columns(3)

# with col1:
#     selected_state = st.multiselect(
#         "State",
#         sorted(df["state"].dropna().unique().tolist())
#     )

# with col2:
#     selected_city = st.multiselect(
#         "City",
#         sorted(df["city"].dropna().unique().tolist())
#     )

# with col3:
#     name_query = st.text_input("Search College Name")

# filtered_df = df.copy()

# if selected_state:
#     filtered_df = filtered_df[filtered_df["state"].isin(selected_state)]

# if selected_city:
#     filtered_df = filtered_df[filtered_df["city"].isin(selected_city)]

# if name_query:
#     filtered_df = filtered_df[
#         filtered_df["college_name"]
#         .fillna("")
#         .str.contains(name_query, case=False)
#     ]

# # =========================================================
# # TABLE VIEW
# # =========================================================

# st.subheader("📋 Aggregated Table")
# st.dataframe(filtered_df, use_container_width=True)

# # =========================================================
# # DOWNLOAD
# # =========================================================

# csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")

# st.download_button(
#     label="⬇️ Download CSV",
#     data=csv_bytes,
#     file_name="universities_table.csv",
#     mime="text/csv"
# )

# # =========================================================
# # ROW INSPECTOR
# # =========================================================

# st.subheader("🧾 Inspect Raw JSON")

# selected_file = st.selectbox(
#     "Select JSON file",
#     filtered_df["file"].tolist()
# )

# if selected_file:
#     path = JSON_DIR / selected_file
#     st.json(json.loads(path.read_text(encoding="utf-8")))
```

## 📁 `pages/4_Overall_Ranking.py`

```python
import streamlit as st
import plotly.express as px
from utils.data_loader import load_qs_data, detect_columns

st.title("📊 QS Overall Rankings")

df = load_qs_data()
cols = detect_columns(df)

if df.empty:
    st.stop()

rank_col = cols["rank"]
uni_col = cols["university"]
year_col = cols["year"]

# ---------------------------
# Filters
# ---------------------------
st.sidebar.header("Filters")

if year_col:
    years = sorted(df[year_col].dropna().unique())
    selected_year = st.sidebar.selectbox("Year", years)
    df = df[df[year_col] == selected_year]

top_n = st.sidebar.slider("Top N", 10, 200, 50)

df[rank_col] = df[rank_col].astype(float)
df = df.sort_values(rank_col).head(top_n)

# ---------------------------
# Chart
# ---------------------------
fig = px.bar(
    df,
    x=rank_col,
    y=uni_col,
    orientation="h",
    title="Top Universities by QS Rank",
    height=800
)

fig.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# Table
# ---------------------------
st.dataframe(df, use_container_width=True)
```

## 📁 `pages/5_📘_Subject_Rankings.py`

```python
import streamlit as st
import plotly.express as px

from utils.data_loader import get_subject_sheets, load_subject_sheet

st.set_page_config(layout="wide")
st.title("📘 QS Rankings by Subject")

sheets = get_subject_sheets()
selected_sheet = st.sidebar.selectbox("Select Subject", sheets)

df = load_subject_sheet(selected_sheet)

if df.empty:
    st.warning("No data detected for this subject.")
    st.stop()

top_n = st.sidebar.slider("Top N", 10, 200, 50)

df = df.sort_values("subject_rank").head(top_n)

fig = px.bar(
    df,
    x="subject_rank",
    y="university",
    orientation="h",
    height=800,
    title=f"Top Universities — {selected_sheet}"
)

fig.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig, use_container_width=True)

st.dataframe(df, use_container_width=True)


# import streamlit as st
# import plotly.express as px

# from utils.data_loader import (
#     get_subject_sheets,
#     load_subject_sheet,
#     detect_columns,
#     clean_rank_column
# )

# # =========================================================
# # PAGE CONFIG
# # =========================================================
# st.set_page_config(layout="wide")
# st.title("📘 QS Rankings by Subject")

# # =========================================================
# # LOAD SUBJECT SHEETS
# # =========================================================
# sheets = get_subject_sheets()

# if not sheets:
#     st.error("❌ Subject dataset failed to load.")
#     st.stop()

# # =========================================================
# # SUBJECT SELECTION
# # =========================================================
# selected_sheet = st.sidebar.selectbox(
#     "📚 Select Subject",
#     sheets
# )

# df = load_subject_sheet(selected_sheet)
# cols = detect_columns(df)

# if df.empty:
#     st.warning("Selected sheet is empty.")
#     st.stop()

# uni_col = cols["university"]
# rank_col = cols["rank"]
# country_col = cols["country"]

# if not uni_col or not rank_col:
#     st.error("❌ Could not detect University or Rank column.")
#     st.write("Detected:", cols)
#     st.write("Columns:", df.columns.tolist())
#     st.stop()

# # =========================================================
# # CLEAN RANKS
# # =========================================================
# df = clean_rank_column(df, rank_col)

# # =========================================================
# # FILTERS
# # =========================================================
# st.sidebar.markdown("### 🎛 Filters")

# top_n = st.sidebar.slider("Top N Universities", 10, 300, 50)

# if country_col and country_col in df.columns:
#     countries = sorted(df[country_col].dropna().unique())
#     selected_country = st.sidebar.selectbox(
#         "Country",
#         ["All"] + countries
#     )

#     if selected_country != "All":
#         df = df[df[country_col] == selected_country]

# # =========================================================
# # SORT + LIMIT
# # =========================================================
# subject_df = (
#     df
#     .sort_values(rank_col)
#     .head(top_n)
# )

# # =========================================================
# # CHART
# # =========================================================
# fig = px.bar(
#     subject_df,
#     x=rank_col,
#     y=uni_col,
#     orientation="h",
#     height=800,
#     title=f"Top Universities — {selected_sheet}"
# )

# fig.update_layout(yaxis={"categoryorder": "total ascending"})
# st.plotly_chart(fig, use_container_width=True)

# # =========================================================
# # TABLE
# # =========================================================
# st.subheader("📋 Detailed Rankings")
# st.dataframe(subject_df, use_container_width=True)

# # =========================================================
# # FOOTER
# # =========================================================
# st.caption("📁 Source: QS Subject Rankings Excel")


# import streamlit as st
# import plotly.express as px
# from utils.data_loader import load_qs_data, detect_columns

# st.title("📘 QS Rankings by Subject")

# df = load_qs_data()
# cols = detect_columns(df)

# subject_col = cols["subject"]
# rank_col = cols["rank"]
# uni_col = cols["university"]

# if not subject_col:
#     st.warning("No subject column detected in dataset.")
#     st.stop()

# # ---------------------------
# # Filters
# # ---------------------------
# subjects = sorted(df[subject_col].dropna().unique())
# selected_subject = st.sidebar.selectbox("Subject", subjects)

# top_n = st.sidebar.slider("Top N", 10, 100, 30)

# filtered = df[df[subject_col] == selected_subject]
# filtered = filtered.sort_values(rank_col).head(top_n)

# # ---------------------------
# # Chart
# # ---------------------------
# fig = px.bar(
#     filtered,
#     x=rank_col,
#     y=uni_col,
#     orientation="h",
#     title=f"Top Universities — {selected_subject}",
#     height=700
# )

# fig.update_layout(yaxis={"categoryorder": "total ascending"})
# st.plotly_chart(fig, use_container_width=True)

# # ---------------------------
# # Table
# # ---------------------------
# st.dataframe(filtered, use_container_width=True)
```

## 📁 `pages/6_📊_Rankings_Dashboard.py`

```python
import streamlit as st
import plotly.express as px

from utils.data_loader import load_qs_overall, get_subject_sheets, load_subject_sheet

st.set_page_config(layout="wide")
st.title("📊 QS Rankings Dashboard")

tab1, tab2 = st.tabs(["🏆 Overall", "📘 By Subject"])

# ======================================================
# OVERALL
# ======================================================
with tab1:
    df = load_qs_overall()

    if df.empty:
        st.error("Overall dataset failed to load.")
        st.stop()

    top_n = st.slider("Top N Universities", 10, 300, 50)

    df = df.sort_values("overall_rank").head(top_n)

    fig = px.bar(
        df,
        x="overall_rank",
        y="university",
        orientation="h",
        height=800,
        title="Top Universities — Overall"
    )

    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df, use_container_width=True)

# ======================================================
# SUBJECT
# ======================================================
with tab2:
    sheets = get_subject_sheets()
    selected_sheet = st.selectbox("Select Subject", sheets)

    df = load_subject_sheet(selected_sheet)

    if df.empty:
        st.warning("No data found for this subject.")
        st.stop()

    top_n = st.slider("Top N (Subject)", 10, 200, 50)

    df = df.sort_values("subject_rank").head(top_n)

    fig = px.bar(
        df,
        x="subject_rank",
        y="university",
        orientation="h",
        height=800,
        title=f"Top Universities — {selected_sheet}"
    )

    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df, use_container_width=True)


# import streamlit as st
# import plotly.express as px

# from utils.data_loader import (
#     load_qs_overall,
#     get_subject_sheets,
#     load_subject_sheet,
#     detect_columns,
#     clean_rank_column
# )

# # =========================================================
# # PAGE CONFIG
# # =========================================================
# st.set_page_config(layout="wide")
# st.title("📊 QS Rankings Dashboard")

# # =========================================================
# # TABS
# # =========================================================
# tab_overall, tab_subject = st.tabs([
#     "🏆 Overall Rankings",
#     "📘 Rankings by Subject"
# ])

# # =========================================================
# # 🏆 OVERALL TAB
# # =========================================================
# with tab_overall:
#     st.subheader("🏆 QS Overall Rankings")

#     df = load_qs_overall()
#     cols = detect_columns(df)

#     if df.empty:
#         st.error("Overall dataset failed to load.")
#         st.stop()

#     uni_col = cols["university"]
#     rank_col = cols["rank"]
#     country_col = cols["country"]

#     if not uni_col or not rank_col:
#         st.error("❌ Could not detect University or Rank column.")
#         st.write(cols)
#         st.write(df.columns.tolist())
#         st.stop()

#     df = clean_rank_column(df, rank_col)

#     # -----------------------
#     # Filters
#     # -----------------------
#     st.sidebar.markdown("### 🏆 Overall Filters")

#     top_n = st.sidebar.slider("Top N Universities", 10, 300, 50)

#     if country_col and country_col in df.columns:
#         countries = sorted(df[country_col].dropna().unique())
#         selected_country = st.sidebar.selectbox(
#             "Country",
#             ["All"] + countries,
#             key="overall_country"
#         )

#         if selected_country != "All":
#             df = df[df[country_col] == selected_country]

#     overall_df = (
#         df
#         .sort_values(rank_col)
#         .head(top_n)
#     )

#     fig = px.bar(
#         overall_df,
#         x=rank_col,
#         y=uni_col,
#         orientation="h",
#         height=800,
#         title="Top Universities (Overall)"
#     )

#     fig.update_layout(yaxis={"categoryorder": "total ascending"})
#     st.plotly_chart(fig, use_container_width=True)

#     st.dataframe(overall_df, use_container_width=True)
#     st.caption("📁 Source: QS Overall Rankings Excel")

# # =========================================================
# # 📘 SUBJECT TAB
# # =========================================================
# with tab_subject:
#     st.subheader("📘 QS Rankings by Subject")

#     sheets = get_subject_sheets()

#     if not sheets:
#         st.error("Subject dataset failed to load.")
#         st.stop()

#     selected_sheet = st.selectbox(
#         "📚 Select Subject",
#         sheets,
#         key="subject_sheet"
#     )

#     df = load_subject_sheet(selected_sheet)
#     cols = detect_columns(df)

#     if df.empty:
#         st.warning("Selected sheet is empty.")
#         st.stop()

#     uni_col = cols["university"]
#     rank_col = cols["rank"]
#     country_col = cols["country"]

#     if not uni_col or not rank_col:
#         st.error("❌ Could not detect University or Rank column.")
#         st.write("Detected:", cols)
#         st.write("Columns:", df.columns.tolist())
#         st.stop()

#     df = clean_rank_column(df, rank_col)

#     # -----------------------
#     # Filters
#     # -----------------------
#     st.sidebar.markdown("### 📘 Subject Filters")

#     top_n_subject = st.sidebar.slider(
#         "Top N (Subject)",
#         10, 300, 50,
#         key="subject_top_n"
#     )

#     if country_col and country_col in df.columns:
#         countries = sorted(df[country_col].dropna().unique())
#         selected_country = st.sidebar.selectbox(
#             "Country (Subject)",
#             ["All"] + countries,
#             key="subject_country"
#         )

#         if selected_country != "All":
#             df = df[df[country_col] == selected_country]

#     subject_df = (
#         df
#         .sort_values(rank_col)
#         .head(top_n_subject)
#     )

#     fig2 = px.bar(
#         subject_df,
#         x=rank_col,
#         y=uni_col,
#         orientation="h",
#         height=800,
#         title=f"Top Universities — {selected_sheet}"
#     )

#     fig2.update_layout(yaxis={"categoryorder": "total ascending"})
#     st.plotly_chart(fig2, use_container_width=True)

#     st.dataframe(subject_df, use_container_width=True)
#     st.caption("📁 Source: QS Subject Rankings Excel")


# import streamlit as st
# import plotly.express as px

# from utils.data_loader import (
#     load_qs_overall,
#     get_subject_sheets,
#     load_subject_sheet,
#     detect_columns,
#     clean_rank_column
# )

# st.set_page_config(layout="wide")
# st.title("📊 QS Rankings Dashboard")

# # =========================================================
# # TABS
# # =========================================================
# tab_overall, tab_subject = st.tabs([
#     "🏆 Overall Rankings",
#     "📘 Rankings by Subject"
# ])

# # =========================================================
# # 🏆 OVERALL TAB
# # =========================================================
# with tab_overall:
#     st.subheader("🏆 QS Overall Rankings")

#     df = load_qs_overall()
#     cols = detect_columns(df)

#     if df.empty:
#         st.error("Overall dataset failed to load.")
#         st.stop()

#     uni_col = cols["university"]
#     rank_col = cols["rank"]
#     year_col = cols["year"]
#     country_col = cols["country"]

#     if not uni_col or not rank_col:
#         st.error("❌ Could not detect University or Rank column.")
#         st.write(cols)
#         st.stop()

#     df = clean_rank_column(df, rank_col)

#     # -----------------------
#     # Filters
#     # -----------------------
#     st.sidebar.header("🏆 Overall Filters")

#     if year_col and year_col in df.columns:
#         years = sorted(df[year_col].dropna().unique())
#         selected_year = st.sidebar.selectbox("Year", ["All"] + list(years))
#         if selected_year != "All":
#             df = df[df[year_col] == selected_year]

#     if country_col and country_col in df.columns:
#         countries = sorted(df[country_col].dropna().unique())
#         selected_country = st.sidebar.selectbox("Country", ["All"] + countries)
#         if selected_country != "All":
#             df = df[df[country_col] == selected_country]

#     top_n = st.sidebar.slider("Top N Universities", 10, 300, 50)

#     overall_df = df.sort_values(rank_col).head(top_n)

#     fig = px.bar(
#         overall_df,
#         x=rank_col,
#         y=uni_col,
#         orientation="h",
#         height=800,
#         title="Top Universities (Overall)"
#     )

#     fig.update_layout(yaxis={"categoryorder": "total ascending"})
#     st.plotly_chart(fig, use_container_width=True)
#     st.dataframe(overall_df, use_container_width=True)

#     st.caption("📁 Source: data/qs_ranking.xlsx")

# # =========================================================
# # 📘 SUBJECT TAB
# # =========================================================
# with tab_subject:
#     st.subheader("📘 QS Rankings by Subject")

#     sheets = get_subject_sheets()

#     if not sheets:
#         st.error("Subject dataset failed to load.")
#         st.stop()

#     selected_sheet = st.selectbox(
#         "Select Subject Sheet",
#         sheets
#     )

#     df = load_subject_sheet(selected_sheet)
#     cols = detect_columns(df)

#     if df.empty:
#         st.warning("Selected sheet is empty.")
#         st.stop()

#     uni_col = cols["university"]
#     rank_col = cols["rank"]
#     country_col = cols["country"]

#     if not uni_col or not rank_col:
#         st.error("❌ Could not detect University or Rank column.")
#         st.write("Detected:", cols)
#         st.stop()

#     df = clean_rank_column(df, rank_col)

#     # -----------------------
#     # Filters
#     # -----------------------
#     st.sidebar.header("📘 Subject Filters")

#     top_n = st.sidebar.slider("Top N (Subject)", 10, 300, 50)

#     if country_col and country_col in df.columns:
#         countries = sorted(df[country_col].dropna().unique())
#         selected_country = st.sidebar.selectbox("Country (Subject)", ["All"] + countries)
#         if selected_country != "All":
#             df = df[df[country_col] == selected_country]

#     subject_df = df.sort_values(rank_col).head(top_n)

#     fig2 = px.bar(
#         subject_df,
#         x=rank_col,
#         y=uni_col,
#         orientation="h",
#         height=800,
#         title=f"Top Universities — {selected_sheet}"
#     )

#     fig2.update_layout(yaxis={"categoryorder": "total ascending"})
#     st.plotly_chart(fig2, use_container_width=True)
#     st.dataframe(subject_df, use_container_width=True)

#     st.caption("📁 Source: data/qs_ranking_subject.xlsx")


# import streamlit as st
# import plotly.express as px
# from utils.data_loader import load_qs_data, detect_columns, clean_rank_column

# # =========================================================
# # PAGE CONFIG
# # =========================================================
# st.set_page_config(layout="wide")
# st.title("📊 QS Rankings Dashboard")

# # =========================================================
# # LOAD DATA
# # =========================================================
# df = load_qs_data()
# cols = detect_columns(df)

# if df.empty:
#     st.error("Dataset is empty or failed to load.")
#     st.stop()

# # =========================================================
# # COLUMN BINDING
# # =========================================================
# uni_col = cols["university"]
# rank_col = cols["rank"]
# subject_col = cols["subject"]
# year_col = cols["year"]
# country_col = cols["country"]

# if not uni_col or not rank_col:
#     st.error("❌ Could not detect University or Rank column.")
#     st.write(cols)
#     st.stop()

# # =========================================================
# # CLEAN RANK COLUMN SAFELY ✅
# # =========================================================
# df = clean_rank_column(df, rank_col)

# # =========================================================
# # GLOBAL FILTERS
# # =========================================================
# st.sidebar.header("🎛 Filters")

# # Year filter
# if year_col and year_col in df.columns:
#     years = sorted(df[year_col].dropna().unique())
#     selected_year = st.sidebar.selectbox("Year", ["All"] + list(years))
#     if selected_year != "All":
#         df = df[df[year_col] == selected_year]

# # Country filter
# if country_col and country_col in df.columns:
#     countries = sorted(df[country_col].dropna().unique())
#     selected_country = st.sidebar.selectbox("Country", ["All"] + list(countries))
#     if selected_country != "All":
#         df = df[df[country_col] == selected_country]

# top_n = st.sidebar.slider("Top N Universities", 10, 300, 50)

# # =========================================================
# # TABS
# # =========================================================
# tab_overall, tab_subject = st.tabs([
#     "🏆 Overall Rankings",
#     "📘 Rankings by Subject"
# ])

# # =========================================================
# # 🏆 OVERALL TAB
# # =========================================================
# with tab_overall:
#     st.subheader("🏆 QS Overall Rankings")

#     overall_df = (
#         df
#         .sort_values(rank_col)
#         .head(top_n)
#     )

#     fig = px.bar(
#         overall_df,
#         x=rank_col,
#         y=uni_col,
#         orientation="h",
#         height=800,
#         title="Top Universities (Overall)"
#     )

#     fig.update_layout(yaxis={"categoryorder": "total ascending"})
#     st.plotly_chart(fig, use_container_width=True)

#     st.dataframe(overall_df, use_container_width=True)

# # =========================================================
# # 📘 SUBJECT TAB
# # =========================================================
# with tab_subject:
#     st.subheader("📘 QS Rankings by Subject")

#     if not subject_col or subject_col not in df.columns:
#         st.warning("⚠️ Subject column not detected in dataset.")
#     else:
#         subjects = sorted(df[subject_col].dropna().unique())

#         selected_subject = st.selectbox(
#             "Select Subject",
#             subjects
#         )

#         subject_df = (
#             df[df[subject_col] == selected_subject]
#             .sort_values(rank_col)
#             .head(top_n)
#         )

#         fig2 = px.bar(
#             subject_df,
#             x=rank_col,
#             y=uni_col,
#             orientation="h",
#             height=800,
#             title=f"Top Universities — {selected_subject}"
#         )

#         fig2.update_layout(yaxis={"categoryorder": "total ascending"})
#         st.plotly_chart(fig2, use_container_width=True)

#         st.dataframe(subject_df, use_container_width=True)

# # =========================================================
# # FOOTER
# # =========================================================
# st.caption("📁 Source: data/qs_ranking.xlsx")
```

## 📁 `pages/7_University_Profile.py`

```python
import streamlit as st
import plotly.express as px

from utils.data_loader import build_combined_rankings

st.set_page_config(layout="wide")
st.title("🎓 University Ranking Profile")

df = build_combined_rankings()

if df.empty:
    st.error("Combined ranking dataset failed to load.")
    st.stop()

# =====================================================
# FILTERS
# =====================================================
st.sidebar.header("🎯 Selection")

universities = sorted(df["university"].dropna().unique())
subjects = sorted(df["subject"].dropna().unique())

selected_uni = st.sidebar.selectbox("University", universities)
selected_subjects = st.sidebar.multiselect(
    "Subjects",
    subjects,
    default=subjects[:5]
)

view_df = df[
    (df["university"] == selected_uni) &
    (df["subject"].isin(selected_subjects))
]

# =====================================================
# KPI
# =====================================================
st.subheader(f"🏫 {selected_uni}")

overall_rank = (
    df[df["university"] == selected_uni]["overall_rank"]
    .dropna()
    .unique()
)

st.metric("🌍 Overall Rank", int(overall_rank[0]) if len(overall_rank) else "N/A")

# =====================================================
# SUBJECT PROFILE
# =====================================================
fig = px.bar(
    view_df,
    x="subject_rank",
    y="subject",
    orientation="h",
    height=600,
    title="Subject Ranking Profile"
)

fig.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig, use_container_width=True)

# =====================================================
# TABLE
# =====================================================
st.subheader("📋 Detailed Rankings")
st.dataframe(
    view_df.sort_values("subject_rank"),
    use_container_width=True
)

# =====================================================
# SCATTER
# =====================================================
st.subheader("📊 Overall vs Subject Rank")

scatter_df = view_df.copy()
scatter_df["overall_rank"] = scatter_df["overall_rank"].fillna(999)

fig2 = px.scatter(
    scatter_df,
    x="overall_rank",
    y="subject_rank",
    text="subject",
    height=500,
    title="Overall Rank vs Subject Rank"
)

fig2.update_traces(textposition="top center")
st.plotly_chart(fig2, use_container_width=True)


# import streamlit as st
# import plotly.express as px

# from utils.data_loader import build_combined_rankings

# st.set_page_config(layout="wide")
# st.title("🎓 University Ranking Profile")

# df = build_combined_rankings()

# if df.empty:
#     st.error("Combined ranking dataset failed to load.")
#     st.stop()

# # =========================================================
# # FILTERS
# # =========================================================
# st.sidebar.header("🎯 Selection")

# universities = sorted(df["university"].dropna().unique())
# subjects = sorted(df["subject"].dropna().unique())

# selected_uni = st.sidebar.selectbox("University", universities)
# selected_subjects = st.sidebar.multiselect(
#     "Subjects",
#     subjects,
#     default=subjects[:5]
# )

# # =========================================================
# # FILTER DATA
# # =========================================================
# view_df = df[
#     (df["university"] == selected_uni) &
#     (df["subject"].isin(selected_subjects))
# ]

# # =========================================================
# # KPI
# # =========================================================
# st.subheader(f"🏫 {selected_uni}")

# overall_rank = (
#     df[df["university"] == selected_uni]["overall_rank"]
#     .dropna()
#     .unique()
# )

# st.metric("🌍 Overall Rank", int(overall_rank[0]) if len(overall_rank) else "N/A")

# # =========================================================
# # SUBJECT PROFILE CHART
# # =========================================================
# fig = px.bar(
#     view_df,
#     x="subject_rank",
#     y="subject",
#     orientation="h",
#     title="Subject Ranking Profile",
#     height=600
# )

# fig.update_layout(yaxis={"categoryorder": "total ascending"})
# st.plotly_chart(fig, use_container_width=True)

# # =========================================================
# # TABLE
# # =========================================================
# st.subheader("📋 Detailed Rankings")

# st.dataframe(
#     view_df.sort_values("subject_rank"),
#     use_container_width=True
# )

# # =========================================================
# # OVERALL VS SUBJECT SCATTER
# # =========================================================
# st.subheader("📊 Overall vs Subject Rank")

# scatter_df = view_df.copy()
# scatter_df["overall_rank"] = scatter_df["overall_rank"].fillna(999)

# fig2 = px.scatter(
#     scatter_df,
#     x="overall_rank",
#     y="subject_rank",
#     text="subject",
#     title="Overall Rank vs Subject Rank",
#     height=500
# )

# fig2.update_traces(textposition="top center")
# fig2.update_xaxes(title="Overall Rank (lower is better)")
# fig2.update_yaxes(title="Subject Rank (lower is better)")

# st.plotly_chart(fig2, use_container_width=True)


# import streamlit as st
# import plotly.express as px

# from utils.data_loader import build_combined_rankings

# st.set_page_config(layout="wide")
# st.title("🎓 University Ranking Profile")

# df = build_combined_rankings()

# if df.empty:
#     st.error("Combined ranking dataset failed to load.")
#     st.stop()

# # =========================================================
# # FILTERS
# # =========================================================
# st.sidebar.header("🎯 Selection")

# universities = sorted(df["university"].dropna().unique())
# subjects = sorted(df["subject"].dropna().unique())

# selected_uni = st.sidebar.selectbox("University", universities)
# selected_subjects = st.sidebar.multiselect(
#     "Subjects",
#     subjects,
#     default=subjects[:5]
# )

# # =========================================================
# # FILTER DATA
# # =========================================================
# view_df = df[
#     (df["university"] == selected_uni) &
#     (df["subject"].isin(selected_subjects))
# ]

# # =========================================================
# # KPI
# # =========================================================
# st.subheader(f"🏫 {selected_uni}")

# overall_rank = (
#     df[df["university"] == selected_uni]["overall_rank"]
#     .dropna()
#     .unique()
# )

# if len(overall_rank) > 0:
#     st.metric("🌍 Overall Rank", int(overall_rank[0]))
# else:
#     st.metric("🌍 Overall Rank", "N/A")

# # =========================================================
# # SUBJECT PROFILE CHART
# # =========================================================
# fig = px.bar(
#     view_df,
#     x="subject_rank",
#     y="subject",
#     orientation="h",
#     title="Subject Ranking Profile",
#     height=600
# )

# fig.update_layout(yaxis={"categoryorder": "total ascending"})
# st.plotly_chart(fig, use_container_width=True)

# # =========================================================
# # TABLE
# # =========================================================
# st.subheader("📋 Detailed Rankings")

# st.dataframe(
#     view_df.sort_values("subject_rank"),
#     use_container_width=True
# )

# # =========================================================
# # OVERALL VS SUBJECT SCATTER
# # =========================================================
# st.subheader("📊 Overall vs Subject Rank")

# scatter_df = view_df.copy()
# scatter_df["overall_rank"] = scatter_df["overall_rank"].fillna(999)

# fig2 = px.scatter(
#     scatter_df,
#     x="overall_rank",
#     y="subject_rank",
#     text="subject",
#     title="Overall Rank vs Subject Rank",
#     height=500
# )

# fig2.update_traces(textposition="top center")
# fig2.update_xaxes(title="Overall Rank (lower is better)")
# fig2.update_yaxes(title="Subject Rank (lower is better)")

# st.plotly_chart(fig2, use_container_width=True)


# import streamlit as st
# import plotly.express as px

# from utils.data_loader import build_combined_rankings

# st.set_page_config(layout="wide")
# st.title("🎓 University Ranking Profile")

# df = build_combined_rankings()

# if df.empty:
#     st.error("Combined ranking dataset failed to load.")
#     st.stop()

# # =========================================================
# # FILTERS
# # =========================================================
# st.sidebar.header("🎯 Selection")

# universities = sorted(df["university"].dropna().unique())
# subjects = sorted(df["subject"].dropna().unique())

# selected_uni = st.sidebar.selectbox("University", universities)
# selected_subjects = st.sidebar.multiselect(
#     "Subjects",
#     subjects,
#     default=subjects[:5]
# )

# # =========================================================
# # FILTER DATA
# # =========================================================
# view_df = df[
#     (df["university"] == selected_uni) &
#     (df["subject"].isin(selected_subjects))
# ]

# # =========================================================
# # KPI
# # =========================================================
# st.subheader(f"🏫 {selected_uni}")

# overall_rank = (
#     df[df["university"] == selected_uni]["overall_rank"]
#     .dropna()
#     .unique()
# )

# if len(overall_rank) > 0:
#     st.metric("🌍 Overall Rank", int(overall_rank[0]))
# else:
#     st.metric("🌍 Overall Rank", "N/A")

# # =========================================================
# # SUBJECT PROFILE CHART
# # =========================================================
# fig = px.bar(
#     view_df,
#     x="subject_rank",
#     y="subject",
#     orientation="h",
#     title="Subject Ranking Profile",
#     height=600
# )

# fig.update_layout(yaxis={"categoryorder": "total ascending"})
# st.plotly_chart(fig, use_container_width=True)

# # =========================================================
# # TABLE
# # =========================================================
# st.subheader("📋 Detailed Rankings")

# st.dataframe(
#     view_df.sort_values("subject_rank"),
#     use_container_width=True
# )

# # =========================================================
# # OVERALL VS SUBJECT SCATTER
# # =========================================================
# st.subheader("📊 Overall vs Subject Rank")

# scatter_df = view_df.copy()
# scatter_df["overall_rank"] = scatter_df["overall_rank"].fillna(999)

# fig2 = px.scatter(
#     scatter_df,
#     x="overall_rank",
#     y="subject_rank",
#     text="subject",
#     title="Overall Rank vs Subject Rank",
#     height=500
# )

# fig2.update_traces(textposition="top center")
# fig2.update_xaxes(title="Overall Rank (lower is better)")
# fig2.update_yaxes(title="Subject Rank (lower is better)")

# st.plotly_chart(fig2, use_container_width=True)


# import streamlit as st
# import plotly.express as px

# from utils.data_loader import build_combined_rankings

# st.set_page_config(layout="wide")
# st.title("🎓 University Ranking Profile")

# df = build_combined_rankings()

# if df.empty:
#     st.error("Combined ranking dataset failed to load.")
#     st.stop()

# # =========================================================
# # FILTERS
# # =========================================================
# st.sidebar.header("🎯 Selection")

# universities = sorted(df["university"].dropna().unique())
# subjects = sorted(df["subject"].dropna().unique())

# selected_uni = st.sidebar.selectbox("University", universities)
# selected_subjects = st.sidebar.multiselect(
#     "Subjects",
#     subjects,
#     default=subjects[:5]
# )

# # =========================================================
# # FILTER DATA
# # =========================================================
# view_df = df[
#     (df["university"] == selected_uni) &
#     (df["subject"].isin(selected_subjects))
# ]

# # =========================================================
# # KPI CARDS
# # =========================================================
# st.subheader(f"🏫 {selected_uni}")

# overall_rank = (
#     df[df["university"] == selected_uni]["overall_rank"]
#     .dropna()
#     .unique()
# )

# if len(overall_rank) > 0:
#     st.metric("🌍 Overall Rank", int(overall_rank[0]))
# else:
#     st.metric("🌍 Overall Rank", "N/A")

# # =========================================================
# # SUBJECT COMPARISON CHART
# # =========================================================
# fig = px.bar(
#     view_df,
#     x="subject_rank",
#     y="subject",
#     orientation="h",
#     title="Subject Ranking Profile",
#     height=600
# )

# fig.update_layout(yaxis={"categoryorder": "total ascending"})
# st.plotly_chart(fig, use_container_width=True)

# # =========================================================
# # TABLE
# # =========================================================
# st.subheader("📋 Detailed Rankings")
# st.dataframe(
#     view_df.sort_values("subject_rank"),
#     use_container_width=True
# )

# # =========================================================
# # CROSS COMPARISON
# # =========================================================
# st.subheader("📊 Overall vs Subject Rank")

# scatter_df = view_df.copy()
# scatter_df["overall_rank"] = scatter_df["overall_rank"].fillna(999)

# fig2 = px.scatter(
#     scatter_df,
#     x="overall_rank",
#     y="subject_rank",
#     text="subject",
#     title="Overall Rank vs Subject Rank",
#     height=500
# )

# fig2.update_traces(textposition="top center")
# fig2.update_xaxes(title="Overall Rank (lower is better)")
# fig2.update_yaxes(title="Subject Rank (lower is better)")
# st.plotly_chart(fig2, use_container_width=True)
```

## 📁 `pages/8_📋_Campus_Subject_Matrix.py`

```python
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import build_combined_rankings

st.set_page_config(layout="wide")
st.title("📋 Campus vs Subject Ranking Matrix")

df = build_combined_rankings()

if df.empty:
    st.error("Combined ranking dataset failed to load.")
    st.stop()

# ======================================================
# SECTION 1 — LONG TABLE (PIVOT MATRIX)
# ======================================================
st.subheader("📊 Campus Ranking Matrix")

# Pivot: rows = university, columns = subject
pivot = pd.pivot_table(
    df,
    index="university",
    columns="subject",
    values="subject_rank",
    aggfunc="min"
).reset_index()

# Attach overall rank
overall = (
    df[["university", "overall_rank"]]
    .drop_duplicates()
)

pivot = pivot.merge(
    overall,
    on="university",
    how="left"
)

# Reorder columns
fixed_cols = ["university", "overall_rank"]
subject_cols = sorted([c for c in pivot.columns if c not in fixed_cols])

pivot = pivot[fixed_cols + subject_cols]

# Sort by overall rank
pivot = pivot.sort_values("overall_rank")

# Filters
st.sidebar.header("🔍 Filters")

top_n = st.sidebar.slider("Top N Campuses", 10, 5000, 50)

pivot_view = pivot.head(top_n)

st.dataframe(
    pivot_view,
    use_container_width=True,
    height=600
)

st.caption("Rows = Campus | Columns = Subject | Values = QS Subject Rank")

# ======================================================
# SECTION 2 — EXPANDERS
# ======================================================
st.divider()
st.subheader("🔍 Campus Detail Explorer")

selected_universities = st.multiselect(
    "Select campuses to expand (optional)",
    options=pivot["university"].tolist(),
    default=pivot["university"].head(5).tolist()
)

expanded_df = df[df["university"].isin(selected_universities)]

for uni in selected_universities:
    uni_df = expanded_df[expanded_df["university"] == uni]

    if uni_df.empty:
        continue

    overall_rank = uni_df["overall_rank"].dropna().unique()
    overall_rank = int(overall_rank[0]) if len(overall_rank) else "N/A"

    with st.expander(f"🏫 {uni}  — Overall Rank: {overall_rank}", expanded=False):

        # Table
        detail_table = (
            uni_df[["subject", "subject_rank"]]
            .sort_values("subject_rank")
        )

        st.dataframe(detail_table, use_container_width=True)

        # Chart
        fig = px.bar(
            detail_table,
            x="subject_rank",
            y="subject",
            orientation="h",
            height=400,
            title=f"{uni} — Subject Rankings"
        )

        fig.update_layout(yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
```

## 📁 `pages/merge_university_links.py`

```python
import streamlit as st
import pandas as pd

# ======================================
# PAGE CONFIG
# ======================================

st.set_page_config(
    page_title="🎓 University CSV Merger",
    layout="wide"
)

st.title("🎓 University CSV Merger")
st.caption("Merge ranking table with scraped university links")

# ======================================
# FILE UPLOAD
# ======================================

col1, col2 = st.columns(2)

with col1:
    file_rankings = st.file_uploader(
        "📊 Upload Rankings CSV (contains `university` column)",
        type=["csv"],
        key="rankings"
    )

with col2:
    file_links = st.file_uploader(
        "🔗 Upload Scraper CSV (contains `tablescraper-selected-row 2` column)",
        type=["csv"],
        key="links"
    )

if not file_rankings or not file_links:
    st.info("⬆️ Upload both CSV files to continue.")
    st.stop()

# ======================================
# LOAD DATA
# ======================================

@st.cache_data
def load_csv(file):
    return pd.read_csv(file)

df_rankings = load_csv(file_rankings)
df_links = load_csv(file_links)

# Normalize column names (strip spaces)
df_rankings.columns = df_rankings.columns.str.strip()
df_links.columns = df_links.columns.str.strip()

# ======================================
# PREVIEW
# ======================================

st.subheader("📄 Data Preview")

tab1, tab2 = st.tabs(["Rankings CSV", "Links CSV"])

with tab1:
    st.write("Columns:", list(df_rankings.columns))
    st.dataframe(df_rankings.head(10), use_container_width=True)

with tab2:
    st.write("Columns:", list(df_links.columns))
    st.dataframe(df_links.head(10), use_container_width=True)

# ======================================
# VALIDATE REQUIRED COLUMNS
# ======================================

LEFT_KEY = "university"
RIGHT_KEY = "tablescraper-selected-row 2"

missing = []
if LEFT_KEY not in df_rankings.columns:
    missing.append(f"`{LEFT_KEY}` not found in Rankings CSV")
if RIGHT_KEY not in df_links.columns:
    missing.append(f"`{RIGHT_KEY}` not found in Links CSV")

if missing:
    st.error("❌ Column validation failed:")
    for m in missing:
        st.write("•", m)
    st.stop()

# ======================================
# MERGE OPTIONS
# ======================================

st.subheader("🔗 Merge Settings")

merge_type = st.selectbox(
    "Join Type",
    ["left", "inner", "right", "outer"],
    index=0
)

case_sensitive = st.checkbox("Case sensitive matching", value=False)

# ======================================
# PREPROCESS MATCH KEYS
# ======================================

df_rank = df_rankings.copy()
df_link = df_links.copy()

if not case_sensitive:
    df_rank["_merge_key"] = df_rank[LEFT_KEY].astype(str).str.lower().str.strip()
    df_link["_merge_key"] = df_link[RIGHT_KEY].astype(str).str.lower().str.strip()
else:
    df_rank["_merge_key"] = df_rank[LEFT_KEY].astype(str).str.strip()
    df_link["_merge_key"] = df_link[RIGHT_KEY].astype(str).str.strip()

# ======================================
# MERGE
# ======================================

merged_df = pd.merge(
    df_rank,
    df_link,
    how=merge_type,
    on="_merge_key",
    suffixes=("_rank", "_link")
)

# Remove helper column
merged_df.drop(columns=["_merge_key"], inplace=True)

# ======================================
# RESULTS
# ======================================

st.subheader("✅ Merge Result")

st.write(f"Rows: {len(merged_df)}")
st.dataframe(merged_df.head(50), use_container_width=True)

# ======================================
# MATCH STATISTICS
# ======================================

matched = merged_df[RIGHT_KEY].notna().sum() if RIGHT_KEY in merged_df.columns else 0
total = len(merged_df)

colA, colB = st.columns(2)
colA.metric("Matched Rows", matched)
colB.metric("Total Rows", total)

# ======================================
# DOWNLOAD
# ======================================

st.subheader("⬇️ Download Merged CSV")

csv_bytes = merged_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download merged_universities.csv",
    data=csv_bytes,
    file_name="merged_universities.csv",
    mime="text/csv"
)

# ======================================
# UNMATCHED RECORDS
# ======================================

if RIGHT_KEY in merged_df.columns:
    st.subheader("⚠️ Unmatched Universities")

    unmatched = merged_df[merged_df[RIGHT_KEY].isna()]

    if len(unmatched) == 0:
        st.success("🎉 All universities matched successfully!")
    else:
        with st.expander(f"Show {len(unmatched)} unmatched rows"):
            st.dataframe(
                unmatched[[LEFT_KEY]],
                use_container_width=True
            )
```

## 📁 `structure_code.py`

```python
import os

IGNORE_DIRS = {
    "__pycache__", ".git", ".idea", ".vscode", "venv", ".venv",
    "env", "build", "dist", "node_modules", "site-packages", "lib", "scraped_html"
}
IGNORE_FILE_EXTENSIONS = {".pyc", ".pyo", ".pyd", ".so", ".dll"}

def build_tree_html(startpath, level=0):
    """Recursively build the directory tree with collapsible HTML."""
    lines = []
    try:
        items = sorted(os.listdir(startpath))
    except PermissionError:
        return lines

    for item in items:
        path = os.path.join(startpath, item)
        if os.path.isdir(path):
            if item in IGNORE_DIRS:
                continue
            indent = "  " * level
            lines.append(f"{indent}<details><summary>📁 {item}/</summary>")
            lines.extend(build_tree_html(path, level + 1))
            lines.append(f"{indent}</details>")
        else:
            ext = os.path.splitext(item)[1]
            if ext in IGNORE_FILE_EXTENSIONS:
                continue
            indent = "  " * (level + 1)
            lines.append(f"{indent}📄 {item}<br>")
    return lines


def save_tree_to_markdown(startpath, output_file="project_directory.md"):
    """Generate a Markdown file with collapsible folders."""
    header = f"# 📦 Project Directory Structure\n\n**Root:** `{os.path.abspath(startpath)}`\n\n"
    tree_html = "\n".join(build_tree_html(startpath))
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(header + tree_html)
    print(f"✅ Collapsible project structure saved to '{output_file}'")


if __name__ == "__main__":
    save_tree_to_markdown(".")
```

## 📁 `utils/data_loader.py`

```python
import pandas as pd
import numpy as np
import streamlit as st
from pathlib import Path
import re

# =========================================================
# DATA PATHS
# =========================================================
QS_OVERALL_PATH = Path("data/2026 QS World University Rankings 1.3 (For qs.com).xlsx")
QS_SUBJECT_PATH = Path("data/2025 QS WUR by Subject - Public Results V1.1.2 (for qs.com) 2_3.xlsx")

# =========================================================
# TEXT NORMALIZATION
# =========================================================

def normalize_key(text: str) -> str:
    """
    Normalize university name for joining.
    """
    return (
        str(text)
        .lower()
        .strip()
        .replace("&", "and")
        .replace("-", "")
        .replace(".", "")
        .replace(",", "")
        .replace(" ", "")
    )

# =========================================================
# RANK ENTITY PARSER
# =========================================================

def parse_rank_entity(value):
    """
    Parse QS rank string into structured entity.

    Output dict:
    {
        raw: original string
        numeric: numeric proxy for sorting
        type: exact | range | unknown
        low: lower bound
        high: upper bound
    }
    """

    if pd.isna(value):
        return {
            "raw": None,
            "numeric": np.nan,
            "type": "unknown",
            "low": None,
            "high": None,
        }

    raw = str(value).strip()
    s = raw.replace("–", "-").replace("=", "").strip()
    numbers = re.findall(r"\d+", s)

    # ---- Range bucket
    if "-" in s and len(numbers) == 2:
        low, high = map(int, numbers)
        return {
            "raw": raw,
            "numeric": int((low + high) / 2),
            "type": "range",
            "low": low,
            "high": high,
        }

    # ---- Exact rank
    if len(numbers) == 1:
        val = int(numbers[0])
        return {
            "raw": raw,
            "numeric": val,
            "type": "exact",
            "low": val,
            "high": val,
        }

    # ---- Unknown
    return {
        "raw": raw,
        "numeric": np.nan,
        "type": "unknown",
        "low": None,
        "high": None,
    }

# =========================================================
# LOAD OVERALL RANKINGS
# =========================================================

@st.cache_data
def load_qs_overall():
    """
    Load and normalize QS Overall ranking Excel.
    """

    raw = pd.read_excel(QS_OVERALL_PATH, header=None)

    # ---- Detect header row safely
    header_row = None
    max_rows = min(40, len(raw))

    for i in range(max_rows):
        row = raw.iloc[i].astype(str).str.lower()
        if row.str.contains("institution|name").any():
            header_row = i
            break

    if header_row is None:
        st.error("❌ Could not detect header row in overall ranking file.")
        return pd.DataFrame()

    df = pd.read_excel(QS_OVERALL_PATH, header=header_row)
    df.columns = [str(c).strip() for c in df.columns]
    df = df.dropna(how="all")

    # ---- University column
    if "Name" in df.columns:
        df["university"] = df["Name"]
    elif "Institution" in df.columns:
        df["university"] = df["Institution"]
    else:
        df["university"] = df.iloc[:, 3]   # fallback

    # ---- Rank source column
    if "2026" in df.columns:
        rank_source = df["2026"]
    elif "Rank" in df.columns:
        rank_source = df["Rank"]
    else:
        rank_source = df.iloc[:, 1]

    # ---- Country (optional)
    if "Country/Territory" in df.columns:
        df["country"] = df["Country/Territory"]
    elif "Location" in df.columns:
        df["country"] = df["Location"]
    else:
        df["country"] = None

    # ---- Parse rank entity
    rank_entities = rank_source.apply(parse_rank_entity)

    df["overall_rank_raw"] = rank_entities.apply(lambda x: x["raw"])
    df["overall_rank_numeric"] = rank_entities.apply(lambda x: x["numeric"])
    df["overall_rank_type"] = rank_entities.apply(lambda x: x["type"])
    df["overall_rank_low"] = rank_entities.apply(lambda x: x["low"])
    df["overall_rank_high"] = rank_entities.apply(lambda x: x["high"])

    # Backward compatibility
    df["overall_rank"] = df["overall_rank_numeric"]

    df = df.dropna(subset=["university", "overall_rank"])

    df["university_key"] = df["university"].apply(normalize_key)

    # ---- Safe selection
    final_cols = [
        "university",
        "overall_rank",
        "overall_rank_raw",
        "overall_rank_type",
        "overall_rank_low",
        "overall_rank_high",
        "university_key",
    ]

    if "country" in df.columns:
        final_cols.insert(2, "country")

    return df[final_cols]

# =========================================================
# SUBJECT SHEETS
# =========================================================

@st.cache_data
def get_subject_sheets():
    xls = pd.ExcelFile(QS_SUBJECT_PATH)
    return xls.sheet_names


@st.cache_data
def load_subject_sheet(sheet_name: str):
    """
    Load and normalize one subject sheet safely.
    """

    raw = pd.read_excel(QS_SUBJECT_PATH, sheet_name=sheet_name, header=None)

    # ---- Detect header row safely
    header_row = None
    max_rows = min(40, len(raw))

    for i in range(max_rows):
        row = raw.iloc[i].astype(str).str.lower()
        if row.str.contains("institution").any():
            header_row = i
            break

    if header_row is None:
        return pd.DataFrame()

    df = pd.read_excel(QS_SUBJECT_PATH, sheet_name=sheet_name, header=header_row)
    df.columns = [str(c).strip() for c in df.columns]
    df = df.dropna(how="all")

    # ---- University column
    if "Institution" in df.columns:
        df["university"] = df["Institution"]
    else:
        df["university"] = df.iloc[:, 2]

    # ---- Rank column (year column)
    rank_col = None
    for c in df.columns:
        if str(c).isdigit():
            rank_col = c
            break

    if rank_col is None:
        return pd.DataFrame()

    rank_entities = df[rank_col].apply(parse_rank_entity)

    df["subject_rank_raw"] = rank_entities.apply(lambda x: x["raw"])
    df["subject_rank_numeric"] = rank_entities.apply(lambda x: x["numeric"])
    df["subject_rank_type"] = rank_entities.apply(lambda x: x["type"])
    df["subject_rank_low"] = rank_entities.apply(lambda x: x["low"])
    df["subject_rank_high"] = rank_entities.apply(lambda x: x["high"])

    # Backward compatibility
    df["subject_rank"] = df["subject_rank_numeric"]

    df["subject"] = sheet_name
    df = df.dropna(subset=["university", "subject_rank"])

    df["university_key"] = df["university"].apply(normalize_key)

    return df[[
        "university",
        "subject",
        "subject_rank",
        "subject_rank_raw",
        "subject_rank_type",
        "subject_rank_low",
        "subject_rank_high",
        "university_key"
    ]]

# =========================================================
# BUILD COMBINED DATASET
# =========================================================

@st.cache_data
def build_combined_rankings():
    overall = load_qs_overall()
    sheets = get_subject_sheets()

    if overall.empty:
        return pd.DataFrame()

    subject_frames = []
    for sheet in sheets:
        df = load_subject_sheet(sheet)
        if not df.empty:
            subject_frames.append(df)

    if not subject_frames:
        return pd.DataFrame()

    subject_df = pd.concat(subject_frames, ignore_index=True)

    combined = subject_df.merge(
        overall,
        on="university_key",
        how="left",
        suffixes=("_subject", "_overall")
    )

    # ---- Normalize university column
    if "university_subject" in combined.columns:
        combined["university"] = combined["university_subject"]
    elif "university_overall" in combined.columns:
        combined["university"] = combined["university_overall"]
    elif "university" in combined.columns:
        combined["university"] = combined["university"]
    else:
        st.error("❌ University column missing after merge.")
        st.write("Columns:", combined.columns.tolist())
        return pd.DataFrame()

    # ---- Cleanup duplicate columns
    drop_cols = [c for c in combined.columns if c.startswith("university_")]
    combined = combined.drop(columns=drop_cols, errors="ignore")

    return combined


# import pandas as pd
# import streamlit as st
# from pathlib import Path

# # =========================================================
# # DATA PATHS
# # =========================================================
# QS_OVERALL_PATH = Path("data/2026 QS World University Rankings 1.3 (For qs.com).xlsx")
# QS_SUBJECT_PATH = Path("data/2025 QS WUR by Subject - Public Results V1.1.2 (for qs.com) 2_3.xlsx")

# # =========================================================
# # AUTO HEADER DETECTOR
# # =========================================================
# def read_excel_with_auto_header(path: Path, sheet_name=0):
#     """
#     Detects the real header row in messy QS Excel files.
#     """

#     raw = pd.read_excel(path, sheet_name=sheet_name, header=None)

#     header_row = None

#     for i, row in raw.iterrows():
#         values = row.astype(str).str.lower().tolist()

#         # Look for institution column
#         if any("institution" in v or "name" in v for v in values):
#             header_row = i
#             break

#         # Look for year columns (2026, 2025)
#         if any(v.strip().isdigit() and len(v.strip()) == 4 for v in values):
#             header_row = i
#             break

#     if header_row is None:
#         st.warning(f"⚠️ Could not detect header row for {path.name}. Using first row.")
#         header_row = 0

#     df = pd.read_excel(path, sheet_name=sheet_name, header=header_row)
#     df.columns = [str(c).strip() for c in df.columns]
#     df = df.dropna(how="all")

#     return df


# # =========================================================
# # LOADERS
# # =========================================================
# @st.cache_data
# def load_qs_overall():
#     if not QS_OVERALL_PATH.exists():
#         st.error(f"Dataset not found: {QS_OVERALL_PATH}")
#         return pd.DataFrame()

#     return read_excel_with_auto_header(QS_OVERALL_PATH)


# @st.cache_data
# def get_subject_sheets():
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return []

#     xls = pd.ExcelFile(QS_SUBJECT_PATH)
#     return xls.sheet_names


# @st.cache_data
# def load_subject_sheet(sheet_name: str):
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return pd.DataFrame()

#     return read_excel_with_auto_header(QS_SUBJECT_PATH, sheet_name=sheet_name)


# # =========================================================
# # COLUMN DETECTOR (QS-AWARE)
# # =========================================================
# def detect_columns(df):
#     cols = list(df.columns)

#     # -----------------------
#     # University column
#     # -----------------------
#     university_col = None
#     for c in cols:
#         name = c.lower().strip()
#         if "institution" in name or "name" in name or "university" in name:
#             university_col = c
#             break

#     # -----------------------
#     # Rank column (latest year)
#     # -----------------------
#     rank_candidates = []
#     for c in cols:
#         c_str = str(c).strip()
#         if c_str.isdigit() and len(c_str) == 4:
#             rank_candidates.append(c)

#     rank_col = sorted(rank_candidates, reverse=True)[0] if rank_candidates else None

#     # -----------------------
#     # Country column
#     # -----------------------
#     country_col = None
#     for c in cols:
#         name = c.lower()
#         if "country" in name or "territory" in name:
#             country_col = c
#             break

#     return {
#         "university": university_col,
#         "rank": rank_col,
#         "country": country_col,
#     }


# # =========================================================
# # CLEAN RANK COLUMN
# # =========================================================
# def clean_rank_column(df, rank_col):
#     if not rank_col or rank_col not in df.columns:
#         return df

#     df = df.copy()

#     # Remove garbage like "=5", "11="
#     df[rank_col] = (
#         df[rank_col]
#         .astype(str)
#         .str.replace(r"[^\d.]", "", regex=True)
#     )

#     df[rank_col] = pd.to_numeric(df[rank_col], errors="coerce")
#     df = df.dropna(subset=[rank_col])
#     df[rank_col] = df[rank_col].astype(int)

#     return df


# # =========================================================
# # BUILD COMBINED DATASET
# # =========================================================
# @st.cache_data
# def build_combined_rankings():
#     """
#     Final schema:
#     university | overall_rank | subject | subject_rank | country
#     """

#     overall_raw = load_qs_overall()
#     subject_sheets = get_subject_sheets()

#     if overall_raw.empty or not subject_sheets:
#         st.error("Overall or Subject datasets not available.")
#         return pd.DataFrame()

#     # =====================================================
#     # PROCESS OVERALL DATASET
#     # =====================================================
#     overall_cols = detect_columns(overall_raw)

#     o_uni = overall_cols["university"]
#     o_rank = overall_cols["rank"]
#     o_country = overall_cols["country"]

#     if not o_uni or not o_rank:
#         st.error("❌ Could not detect university or rank column in OVERALL dataset.")
#         st.write("Detected mapping:", overall_cols)
#         st.write("Columns:", overall_raw.columns.tolist())
#         return pd.DataFrame()

#     overall_raw = clean_rank_column(overall_raw, o_rank)

#     selected_cols = [o_uni, o_rank]
#     if o_country and o_country in overall_raw.columns:
#         selected_cols.append(o_country)

#     selected_cols = list(dict.fromkeys(selected_cols))

#     overall_df = overall_raw[selected_cols].copy()

#     overall_df = overall_df.rename(columns={
#         o_uni: "university",
#         o_rank: "overall_rank",
#         **({o_country: "country"} if o_country and o_country in overall_df.columns else {})
#     })

#     if "university" not in overall_df.columns:
#         st.error("❌ University column missing after normalization.")
#         st.write(overall_df.columns.tolist())
#         return pd.DataFrame()

#     overall_df["university_key"] = (
#         overall_df["university"]
#         .astype(str)
#         .str.lower()
#         .str.replace(r"[^a-z0-9]+", "", regex=True)
#     )

#     # =====================================================
#     # PROCESS SUBJECT SHEETS
#     # =====================================================
#     subject_frames = []

#     for sheet in subject_sheets:
#         raw = load_subject_sheet(sheet)
#         cols = detect_columns(raw)

#         s_uni = cols["university"]
#         s_rank = cols["rank"]

#         if not s_uni or not s_rank:
#             continue

#         raw = clean_rank_column(raw, s_rank)

#         tmp = raw[[s_uni, s_rank]].copy()
#         tmp["subject"] = sheet

#         tmp = tmp.rename(columns={
#             s_uni: "university",
#             s_rank: "subject_rank"
#         })

#         tmp["university_key"] = (
#             tmp["university"]
#             .astype(str)
#             .str.lower()
#             .str.replace(r"[^a-z0-9]+", "", regex=True)
#         )

#         subject_frames.append(tmp)

#     if not subject_frames:
#         st.error("❌ No subject sheets could be parsed.")
#         return pd.DataFrame()

#     subject_df = pd.concat(subject_frames, ignore_index=True)

#     # =====================================================
#     # MERGE SAFELY
#     # =====================================================
#     combined = subject_df.merge(
#         overall_df,
#         on="university_key",
#         how="left",
#         suffixes=("_subject", "_overall")
#     )

#     # Normalize university column
#     if "university_subject" in combined.columns:
#         combined = combined.rename(columns={
#             "university_subject": "university"
#         })

#     if "university_overall" in combined.columns:
#         combined = combined.drop(columns=["university_overall"])

#     combined = combined.drop(columns=["university_key"], errors="ignore")

#     return combined

# import pandas as pd
# import streamlit as st
# from pathlib import Path

# # =========================================================
# # DATA PATHS
# # =========================================================
# # QS_OVERALL_PATH = Path("data/qs_ranking.xlsx")
# # QS_SUBJECT_PATH = Path("data/qs_ranking_subject.xlsx")
# QS_OVERALL_PATH = Path("data/2026 QS World University Rankings 1.3 (For qs.com).xlsx")
# QS_SUBJECT_PATH = Path("data/2025 QS WUR by Subject - Public Results V1.1.2 (for qs.com) 2_3.xlsx")

# # =========================================================
# # LOADERS
# # =========================================================
# @st.cache_data
# def load_qs_overall():
#     if not QS_OVERALL_PATH.exists():
#         st.error(f"Dataset not found: {QS_OVERALL_PATH}")
#         return pd.DataFrame()

#     df = pd.read_excel(QS_OVERALL_PATH)
#     df.columns = [str(c).strip() for c in df.columns]
#     df = df.dropna(how="all")
#     return df


# @st.cache_data
# def get_subject_sheets():
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return []

#     xls = pd.ExcelFile(QS_SUBJECT_PATH)
#     return xls.sheet_names


# @st.cache_data
# def load_subject_sheet(sheet_name: str):
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return pd.DataFrame()

#     df = pd.read_excel(QS_SUBJECT_PATH, sheet_name=sheet_name)
#     df.columns = [str(c).strip() for c in df.columns]
#     df = df.dropna(how="all")
#     return df

# # =========================================================
# # QS-SPECIFIC COLUMN DETECTOR
# # =========================================================
# def detect_columns(df):
#     """
#     Detect QS columns reliably.
#     Handles year-based rank columns like '2025', '2024'.
#     """

#     cols = list(df.columns)

#     # ---------------------------
#     # University column
#     # ---------------------------
#     university_col = None
#     for c in cols:
#         name = c.lower().strip()
#         if "institution" in name or "university" in name:
#             university_col = c
#             break

#     # ---------------------------
#     # Rank column (latest year)
#     # ---------------------------
#     rank_candidates = []
#     for c in cols:
#         c_str = str(c).strip()
#         if c_str.isdigit() and len(c_str) == 4:
#             rank_candidates.append(c)

#     rank_col = None
#     if rank_candidates:
#         rank_col = sorted(rank_candidates, reverse=True)[0]

#     # ---------------------------
#     # Country column
#     # ---------------------------
#     country_col = None
#     for c in cols:
#         name = c.lower()
#         if "country" in name or "territory" in name:
#             country_col = c
#             break

#     return {
#         "university": university_col,
#         "rank": rank_col,
#         "country": country_col,
#     }

# # =========================================================
# # SAFE RANK CLEANER
# # =========================================================
# def clean_rank_column(df, rank_col):
#     if not rank_col or rank_col not in df.columns:
#         return df

#     df = df.copy()

#     # Remove non-numeric garbage safely (e.g., "=5", "11=")
#     df[rank_col] = (
#         df[rank_col]
#         .astype(str)
#         .str.replace(r"[^\d.]", "", regex=True)
#     )

#     df[rank_col] = pd.to_numeric(df[rank_col], errors="coerce")
#     df = df.dropna(subset=[rank_col])
#     df[rank_col] = df[rank_col].astype(int)

#     return df

# # =========================================================
# # BUILD COMBINED DATASET
# # =========================================================
# @st.cache_data
# def build_combined_rankings():
#     """
#     Output schema:
#     university | overall_rank | subject | subject_rank | country
#     """

#     overall_raw = load_qs_overall()
#     subject_sheets = get_subject_sheets()

#     if overall_raw.empty or not subject_sheets:
#         st.error("Overall or Subject datasets not available.")
#         return pd.DataFrame()

#     # =====================================================
#     # PROCESS OVERALL DATASET
#     # =====================================================
#     overall_cols = detect_columns(overall_raw)
#     o_uni = overall_cols["university"]
#     o_rank = overall_cols["rank"]
#     o_country = overall_cols["country"]

#     if not o_uni or not o_rank:
#         st.error("Could not detect university or rank column in overall dataset.")
#         st.write("Detected mapping:", overall_cols)
#         st.write("Available columns:", overall_raw.columns.tolist())
#         return pd.DataFrame()

#     overall_raw = clean_rank_column(overall_raw, o_rank)

#     # Safe column selection
#     selected_cols = [o_uni, o_rank]
#     if o_country and o_country in overall_raw.columns:
#         selected_cols.append(o_country)

#     selected_cols = list(dict.fromkeys(selected_cols))  # deduplicate

#     overall_df = overall_raw[selected_cols].copy()

#     # Explicit rename
#     rename_map = {
#         o_uni: "university",
#         o_rank: "overall_rank",
#     }
#     if o_country and o_country in overall_df.columns:
#         rename_map[o_country] = "country"

#     overall_df = overall_df.rename(columns=rename_map)

#     # Validate
#     if "university" not in overall_df.columns or "overall_rank" not in overall_df.columns:
#         st.error("Column normalization failed for overall dataset.")
#         st.write("Detected mapping:", overall_cols)
#         st.write("Columns after rename:", overall_df.columns.tolist())
#         return pd.DataFrame()

#     # Normalize join key
#     overall_df["university_key"] = (
#         overall_df["university"]
#         .astype(str)
#         .str.lower()
#         .str.replace(r"[^a-z0-9]+", "", regex=True)
#     )

#     # =====================================================
#     # PROCESS SUBJECT DATASETS
#     # =====================================================
#     subject_frames = []

#     for sheet in subject_sheets:
#         raw = load_subject_sheet(sheet)
#         cols = detect_columns(raw)

#         s_uni = cols["university"]
#         s_rank = cols["rank"]

#         if not s_uni or not s_rank:
#             continue

#         raw = clean_rank_column(raw, s_rank)

#         tmp = raw[[s_uni, s_rank]].copy()
#         tmp["subject"] = sheet

#         tmp = tmp.rename(columns={
#             s_uni: "university",
#             s_rank: "subject_rank"
#         })

#         if "university" not in tmp.columns or "subject_rank" not in tmp.columns:
#             continue

#         tmp["university_key"] = (
#             tmp["university"]
#             .astype(str)
#             .str.lower()
#             .str.replace(r"[^a-z0-9]+", "", regex=True)
#         )

#         subject_frames.append(tmp)

#     if not subject_frames:
#         st.error("No valid subject sheets could be processed.")
#         return pd.DataFrame()

#     subject_df = pd.concat(subject_frames, ignore_index=True)

#     # =====================================================
#     # MERGE
#     # =====================================================
#     combined = subject_df.merge(
#         overall_df,
#         on="university_key",
#         how="left"
#     )

#     combined = combined.drop(columns=["university_key"], errors="ignore")

#     return combined


# import pandas as pd
# import streamlit as st
# from pathlib import Path

# # =========================================================
# # DATA PATHS
# # =========================================================
# # QS_OVERALL_PATH = Path("data/qs_ranking.xlsx")
# # QS_SUBJECT_PATH = Path("data/qs_ranking_subject.xlsx")
# QS_OVERALL_PATH = Path("data/2026 QS World University Rankings 1.3 (For qs.com).xlsx")
# QS_SUBJECT_PATH = Path("data/2025 QS WUR by Subject - Public Results V1.1.2 (for qs.com) 2_3.xlsx")

# # =========================================================
# # LOADERS
# # =========================================================
# @st.cache_data
# def load_qs_overall():
#     if not QS_OVERALL_PATH.exists():
#         st.error(f"Dataset not found: {QS_OVERALL_PATH}")
#         return pd.DataFrame()

#     df = pd.read_excel(QS_OVERALL_PATH)
#     df.columns = [str(c).strip() for c in df.columns]
#     df = df.dropna(how="all")
#     return df


# @st.cache_data
# def get_subject_sheets():
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return []

#     xls = pd.ExcelFile(QS_SUBJECT_PATH)
#     return xls.sheet_names


# @st.cache_data
# def load_subject_sheet(sheet_name: str):
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return pd.DataFrame()

#     df = pd.read_excel(QS_SUBJECT_PATH, sheet_name=sheet_name)
#     df.columns = [str(c).strip() for c in df.columns]
#     df = df.dropna(how="all")
#     return df

# # =========================================================
# # QS-SPECIFIC COLUMN DETECTOR
# # =========================================================
# def detect_columns(df):
#     """
#     Detect QS columns reliably.
#     Handles year-based rank columns like '2025', '2024'.
#     """

#     cols = list(df.columns)

#     # ---------------------------
#     # University column
#     # ---------------------------
#     university_col = None
#     for c in cols:
#         name = c.lower().strip()
#         if "institution" in name or "university" in name:
#             university_col = c
#             break

#     # ---------------------------
#     # Rank column (latest year)
#     # ---------------------------
#     rank_candidates = []
#     for c in cols:
#         c_str = str(c).strip()
#         if c_str.isdigit() and len(c_str) == 4:
#             rank_candidates.append(c)

#     rank_col = None
#     if rank_candidates:
#         rank_col = sorted(rank_candidates, reverse=True)[0]

#     # ---------------------------
#     # Country column
#     # ---------------------------
#     country_col = None
#     for c in cols:
#         name = c.lower()
#         if "country" in name or "territory" in name:
#             country_col = c
#             break

#     return {
#         "university": university_col,
#         "rank": rank_col,
#         "country": country_col,
#     }

# # =========================================================
# # SAFE RANK CLEANER
# # =========================================================
# def clean_rank_column(df, rank_col):
#     if not rank_col or rank_col not in df.columns:
#         return df

#     df = df.copy()

#     # Remove non-numeric garbage safely (e.g., "=5", "11=")
#     df[rank_col] = (
#         df[rank_col]
#         .astype(str)
#         .str.replace(r"[^\d.]", "", regex=True)
#     )

#     df[rank_col] = pd.to_numeric(df[rank_col], errors="coerce")
#     df = df.dropna(subset=[rank_col])
#     df[rank_col] = df[rank_col].astype(int)

#     return df

# # =========================================================
# # BUILD COMBINED DATASET
# # =========================================================
# @st.cache_data
# def build_combined_rankings():
#     """
#     Output schema:
#     university | overall_rank | subject | subject_rank | country
#     """

#     overall_raw = load_qs_overall()
#     subject_sheets = get_subject_sheets()

#     if overall_raw.empty or not subject_sheets:
#         st.error("Overall or Subject datasets not available.")
#         return pd.DataFrame()

#     # =====================================================
#     # PROCESS OVERALL DATASET
#     # =====================================================
#     overall_cols = detect_columns(overall_raw)
#     o_uni = overall_cols["university"]
#     o_rank = overall_cols["rank"]
#     o_country = overall_cols["country"]

#     if not o_uni or not o_rank:
#         st.error("Could not detect university or rank column in overall dataset.")
#         st.write("Detected mapping:", overall_cols)
#         st.write("Available columns:", overall_raw.columns.tolist())
#         return pd.DataFrame()

#     overall_raw = clean_rank_column(overall_raw, o_rank)

#     # Safe column selection
#     selected_cols = [o_uni, o_rank]
#     if o_country and o_country in overall_raw.columns:
#         selected_cols.append(o_country)

#     selected_cols = list(dict.fromkeys(selected_cols))  # deduplicate

#     overall_df = overall_raw[selected_cols].copy()

#     # Explicit rename
#     rename_map = {
#         o_uni: "university",
#         o_rank: "overall_rank",
#     }
#     if o_country and o_country in overall_df.columns:
#         rename_map[o_country] = "country"

#     overall_df = overall_df.rename(columns=rename_map)

#     # Validate
#     if "university" not in overall_df.columns or "overall_rank" not in overall_df.columns:
#         st.error("Column normalization failed for overall dataset.")
#         st.write("Detected mapping:", overall_cols)
#         st.write("Columns after rename:", overall_df.columns.tolist())
#         return pd.DataFrame()

#     # Normalize join key
#     overall_df["university_key"] = (
#         overall_df["university"]
#         .astype(str)
#         .str.lower()
#         .str.replace(r"[^a-z0-9]+", "", regex=True)
#     )

#     # =====================================================
#     # PROCESS SUBJECT DATASETS
#     # =====================================================
#     subject_frames = []

#     for sheet in subject_sheets:
#         raw = load_subject_sheet(sheet)
#         cols = detect_columns(raw)

#         s_uni = cols["university"]
#         s_rank = cols["rank"]

#         if not s_uni or not s_rank:
#             continue

#         raw = clean_rank_column(raw, s_rank)

#         tmp = raw[[s_uni, s_rank]].copy()
#         tmp["subject"] = sheet

#         tmp = tmp.rename(columns={
#             s_uni: "university",
#             s_rank: "subject_rank"
#         })

#         if "university" not in tmp.columns or "subject_rank" not in tmp.columns:
#             continue

#         tmp["university_key"] = (
#             tmp["university"]
#             .astype(str)
#             .str.lower()
#             .str.replace(r"[^a-z0-9]+", "", regex=True)
#         )

#         subject_frames.append(tmp)

#     if not subject_frames:
#         st.error("No valid subject sheets could be processed.")
#         return pd.DataFrame()

#     subject_df = pd.concat(subject_frames, ignore_index=True)

#     # =====================================================
#     # MERGE
#     # =====================================================
#     combined = subject_df.merge(
#         overall_df,
#         on="university_key",
#         how="left"
#     )

#     combined = combined.drop(columns=["university_key"], errors="ignore")

#     return combined


# import pandas as pd
# import streamlit as st
# from pathlib import Path

# # =========================================================
# # DATA PATHS
# # =========================================================
# # QS_OVERALL_PATH = Path("data/qs_ranking.xlsx")
# # QS_SUBJECT_PATH = Path("data/qs_ranking_subject.xlsx")
# QS_OVERALL_PATH = Path("data/2026 QS World University Rankings 1.3 (For qs.com).xlsx")
# QS_SUBJECT_PATH = Path("data/2025 QS WUR by Subject - Public Results V1.1.2 (for qs.com) 2_3.xlsx")

# # =========================================================
# # LOADERS
# # =========================================================
# @st.cache_data
# def load_qs_overall():
#     if not QS_OVERALL_PATH.exists():
#         st.error(f"Dataset not found: {QS_OVERALL_PATH}")
#         return pd.DataFrame()

#     df = pd.read_excel(QS_OVERALL_PATH)
#     df.columns = [str(c).strip() for c in df.columns]
#     df = df.dropna(how="all")
#     return df


# @st.cache_data
# def get_subject_sheets():
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return []

#     xls = pd.ExcelFile(QS_SUBJECT_PATH)
#     return xls.sheet_names


# @st.cache_data
# def load_subject_sheet(sheet_name: str):
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return pd.DataFrame()

#     df = pd.read_excel(QS_SUBJECT_PATH, sheet_name=sheet_name)
#     df.columns = [str(c).strip() for c in df.columns]
#     df = df.dropna(how="all")
#     return df

# # =========================================================
# # COLUMN DETECTION
# # =========================================================
# def detect_columns(df):
#     """
#     QS-specific column detector.
#     Handles year-based rank columns like '2025', '2024'.
#     """

#     cols = list(df.columns)

#     # ---------------------------
#     # University column
#     # ---------------------------
#     university_col = None
#     for c in cols:
#         name = c.lower().strip()
#         if "institution" in name or "university" in name:
#             university_col = c
#             break

#     # ---------------------------
#     # Rank column (year-based)
#     # ---------------------------
#     rank_col = None
#     year_candidates = []

#     for c in cols:
#         c_str = str(c).strip()
#         # Detect year columns like "2025", "2024"
#         if c_str.isdigit() and len(c_str) == 4:
#             year_candidates.append(c)

#     # Use the latest year if multiple exist
#     if year_candidates:
#         rank_col = sorted(year_candidates, reverse=True)[0]

#     # ---------------------------
#     # Country column
#     # ---------------------------
#     country_col = None
#     for c in cols:
#         name = c.lower()
#         if "country" in name or "territory" in name:
#             country_col = c
#             break

#     return {
#         "university": university_col,
#         "rank": rank_col,
#         "country": country_col,
#     }

# # def detect_columns(df):
# #     def find(names):
# #         for col in df.columns:
# #             for n in names:
# #                 if n.lower() in col.lower():
# #                     return col
# #         return None

# #     return {
# #         "university": find(["institution", "university", "name"]),
# #         "rank": find(["rank", "2025", "position"]),
# #         "year": find(["year"]),
# #         "country": find(["country", "territory", "location", "nation"]),
# #         "score": find(["score"]),
# #     }

# # =========================================================
# # SAFE RANK CLEANER
# # =========================================================
# def clean_rank_column(df, rank_col):
#     if not rank_col or rank_col not in df.columns:
#         return df

#     df = df.copy()

#     df[rank_col] = (
#         df[rank_col]
#         .astype(str)
#         .str.replace(r"[^\d.]", "", regex=True)
#     )

#     df[rank_col] = pd.to_numeric(df[rank_col], errors="coerce")
#     df = df.dropna(subset=[rank_col])
#     df[rank_col] = df[rank_col].astype(int)

#     return df

# =========================================================
# BUILD COMBINED DATASET
# =========================================================
# @st.cache_data
# def build_combined_rankings():
#     """
#     Output schema:
#     university | overall_rank | subject | subject_rank | country
#     """

#     overall_df = load_qs_overall()
#     subject_sheets = get_subject_sheets()

#     if overall_df.empty or not subject_sheets:
#         st.error("Overall or Subject datasets not available.")
#         return pd.DataFrame()

#     # -----------------------------
#     # Process Overall
#     # -----------------------------
#     overall_cols = detect_columns(overall_df)
#     o_uni = overall_cols["university"]
#     o_rank = overall_cols["rank"]
#     o_country = overall_cols["country"]

#     if not o_uni or not o_rank:
#         st.error("Could not detect university or rank column in overall dataset.")
#         return pd.DataFrame()

#     overall_df = clean_rank_column(overall_df, o_rank)

#     selected_cols = {
#         o_uni: "university",
#         o_rank: "overall_rank",
#     }

#     if o_country and o_country in overall_df.columns:
#         selected_cols[o_country] = "country"

#     overall_df = (
#         overall_df[list(selected_cols.keys())]
#         .rename(columns=selected_cols)
#     )

#     overall_df["university_key"] = (
#         overall_df["university"]
#         .str.lower()
#         .str.replace(r"[^a-z0-9]+", "", regex=True)
#     )

#     # -----------------------------
#     # Process Subject Sheets
#     # -----------------------------
#     subject_frames = []

#     for sheet in subject_sheets:
#         df = load_subject_sheet(sheet)
#         cols = detect_columns(df)

#         s_uni = cols["university"]
#         s_rank = cols["rank"]

#         if not s_uni or not s_rank:
#             continue

#         df = clean_rank_column(df, s_rank)

#         tmp = df[[s_uni, s_rank]].copy()
#         tmp["subject"] = sheet

#         tmp = tmp.rename(columns={
#             s_uni: "university",
#             s_rank: "subject_rank"
#         })

#         tmp["university_key"] = (
#             tmp["university"]
#             .str.lower()
#             .str.replace(r"[^a-z0-9]+", "", regex=True)
#         )

#         subject_frames.append(tmp)

#     if not subject_frames:
#         st.error("No valid subject sheets could be processed.")
#         return pd.DataFrame()

#     subject_df = pd.concat(subject_frames, ignore_index=True)

#     # -----------------------------
#     # Merge
#     # -----------------------------
#     combined = subject_df.merge(
#         overall_df,
#         on="university_key",
#         how="left"
#     )

#     combined = combined.drop(columns=["university_key"])

#     return combined

# @st.cache_data
# def build_combined_rankings():
#     """
#     Output schema:
#     university | overall_rank | subject | subject_rank | country
#     """

#     overall_raw = load_qs_overall()
#     subject_sheets = get_subject_sheets()

#     if overall_raw.empty or not subject_sheets:
#         st.error("Overall or Subject datasets not available.")
#         return pd.DataFrame()

#     # =====================================================
#     # PROCESS OVERALL DATASET
#     # =====================================================
#     overall_cols = detect_columns(overall_raw)
#     o_uni = overall_cols.get("university")
#     o_rank = overall_cols.get("rank")
#     o_country = overall_cols.get("country")

#     if not o_uni or not o_rank:
#         st.error("Could not detect university or rank column in overall dataset.")
#         st.write("Detected columns:", overall_cols)
#         st.write("Actual dataframe columns:", overall_raw.columns.tolist())
#         return pd.DataFrame()

#     # Clean ranks
#     overall_raw = clean_rank_column(overall_raw, o_rank)

#     # Select existing columns safely
#     selected_cols = [o_uni, o_rank]
#     if o_country and o_country in overall_raw.columns:
#         selected_cols.append(o_country)

#     overall_df = overall_raw[selected_cols].copy()

#     # Explicit renaming
#     rename_map = {
#         o_uni: "university",
#         o_rank: "overall_rank",
#     }
#     if o_country and o_country in overall_df.columns:
#         rename_map[o_country] = "country"

#     overall_df = overall_df.rename(columns=rename_map)

#     # Validate rename
#     if "university" not in overall_df.columns or "overall_rank" not in overall_df.columns:
#         st.error("Column normalization failed for overall dataset.")
#         st.write("Columns after rename:", overall_df.columns.tolist())
#         return pd.DataFrame()

#     # Normalize join key
#     overall_df["university_key"] = (
#         overall_df["university"]
#         .astype(str)
#         .str.lower()
#         .str.replace(r"[^a-z0-9]+", "", regex=True)
#     )

#     # =====================================================
#     # PROCESS SUBJECT DATASETS
#     # =====================================================
#     subject_frames = []

#     for sheet in subject_sheets:
#         raw = load_subject_sheet(sheet)
#         cols = detect_columns(raw)

#         s_uni = cols.get("university")
#         s_rank = cols.get("rank")

#         if not s_uni or not s_rank:
#             continue

#         raw = clean_rank_column(raw, s_rank)

#         tmp = raw[[s_uni, s_rank]].copy()
#         tmp["subject"] = sheet

#         tmp = tmp.rename(columns={
#             s_uni: "university",
#             s_rank: "subject_rank"
#         })

#         # Validate
#         if "university" not in tmp.columns or "subject_rank" not in tmp.columns:
#             continue

#         tmp["university_key"] = (
#             tmp["university"]
#             .astype(str)
#             .str.lower()
#             .str.replace(r"[^a-z0-9]+", "", regex=True)
#         )

#         subject_frames.append(tmp)

#     if not subject_frames:
#         st.error("No valid subject sheets could be processed.")
#         return pd.DataFrame()

#     subject_df = pd.concat(subject_frames, ignore_index=True)

#     # =====================================================
#     # MERGE
#     # =====================================================
#     combined = subject_df.merge(
#         overall_df,
#         on="university_key",
#         how="left",
#         suffixes=("_subject", "_overall")
#     )

#     combined = combined.drop(columns=["university_key"], errors="ignore")

#     return combined



# import pandas as pd
# import streamlit as st
# from pathlib import Path

# # =========================================================
# # DATA PATHS
# # =========================================================
# QS_OVERALL_PATH = Path("data/2026 QS World University Rankings 1.3 (For qs.com).xlsx")
# QS_SUBJECT_PATH = Path("data/2025 QS WUR by Subject - Public Results V1.1.2 (for qs.com) 2_3.xlsx")

# # =========================================================
# # LOADERS
# # =========================================================
# @st.cache_data
# def load_qs_overall():
#     if not QS_OVERALL_PATH.exists():
#         st.error(f"Dataset not found: {QS_OVERALL_PATH}")
#         return pd.DataFrame()

#     df = pd.read_excel(QS_OVERALL_PATH)
#     df.columns = [str(c).strip() for c in df.columns]
#     df = df.dropna(how="all")
#     return df


# @st.cache_data
# def get_subject_sheets():
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return []

#     xls = pd.ExcelFile(QS_SUBJECT_PATH)
#     return xls.sheet_names


# @st.cache_data
# def load_subject_sheet(sheet_name: str):
#     if not QS_SUBJECT_PATH.exists():
#         st.error(f"Dataset not found: {QS_SUBJECT_PATH}")
#         return pd.DataFrame()

#     df = pd.read_excel(QS_SUBJECT_PATH, sheet_name=sheet_name)
#     df.columns = [str(c).strip() for c in df.columns]
#     df = df.dropna(how="all")
#     return df

# # =========================================================
# # COLUMN DETECTION
# # =========================================================
# def detect_columns(df):
#     def find(names):
#         for col in df.columns:
#             for n in names:
#                 if n.lower() in col.lower():
#                     return col
#         return None

#     return {
#         "university": find(["institution", "university", "name"]),
#         "rank": find(["rank", "2025", "position"]),
#         "year": find(["year"]),
#         "subject": find(["subject", "field", "discipline"]),
#         "country": find(["country", "territory", "location", "nation"]),
#         "region": find(["region"]),
#         "score": find(["score"]),
#         "academic": find(["academic"]),
#         "employer": find(["employer"]),
#         "citations": find(["citation"]),
#     }

# # =========================================================
# # SAFE RANK CLEANER
# # =========================================================
# def clean_rank_column(df, rank_col):
#     if not rank_col or rank_col not in df.columns:
#         return df

#     df = df.copy()

#     # Remove non-numeric garbage safely
#     df[rank_col] = (
#         df[rank_col]
#         .astype(str)
#         .str.replace(r"[^\d.]", "", regex=True)
#     )

#     df[rank_col] = pd.to_numeric(df[rank_col], errors="coerce")
#     df = df.dropna(subset=[rank_col])

#     df[rank_col] = df[rank_col].astype(int)
#     return df

# # =========================================================
# # BUILD COMBINED DATASET
# # =========================================================
# @st.cache_data
# def build_combined_rankings():
#     """
#     Combine:
#       - Overall QS rankings
#       - Subject QS rankings (all sheets)
#     Into a single normalized table.
#     """

#     overall_df = load_qs_overall()
#     subject_sheets = get_subject_sheets()

#     if overall_df.empty or not subject_sheets:
#         return pd.DataFrame()

#     # -----------------------------
#     # Detect columns
#     # -----------------------------
#     overall_cols = detect_columns(overall_df)
#     o_uni = overall_cols["university"]
#     o_rank = overall_cols["rank"]
#     o_country = overall_cols["country"]

#     if not o_uni or not o_rank:
#         return pd.DataFrame()

#     overall_df = clean_rank_column(overall_df, o_rank)

#     overall_df = overall_df[[o_uni, o_rank, o_country]].rename(
#         columns={
#             o_uni: "university",
#             o_rank: "overall_rank",
#             o_country: "country"
#         }
#     )

#     # Normalize join key
#     overall_df["university_key"] = (
#         overall_df["university"]
#         .str.lower()
#         .str.replace(r"[^a-z0-9]+", "", regex=True)
#     )

#     # -----------------------------
#     # Load all subject sheets
#     # -----------------------------
#     subject_frames = []

#     for sheet in subject_sheets:
#         df = load_subject_sheet(sheet)
#         cols = detect_columns(df)

#         s_uni = cols["university"]
#         s_rank = cols["rank"]

#         if not s_uni or not s_rank:
#             continue

#         df = clean_rank_column(df, s_rank)

#         tmp = df[[s_uni, s_rank]].copy()
#         tmp["subject"] = sheet

#         tmp = tmp.rename(columns={
#             s_uni: "university",
#             s_rank: "subject_rank"
#         })

#         tmp["university_key"] = (
#             tmp["university"]
#             .str.lower()
#             .str.replace(r"[^a-z0-9]+", "", regex=True)
#         )

#         subject_frames.append(tmp)

#     subject_df = pd.concat(subject_frames, ignore_index=True)

#     # -----------------------------
#     # Merge
#     # -----------------------------
#     combined = subject_df.merge(
#         overall_df,
#         on="university_key",
#         how="left"
#     )

#     combined = combined.drop(columns=["university_key"])

#     return combined

# import pandas as pd
# import streamlit as st
# from pathlib import Path

# DATA_PATH = Path("data/2026 QS World University Rankings 1.3 (For qs.com).xlsx")

# @st.cache_data
# def load_qs_data():
#     if not DATA_PATH.exists():
#         st.error(f"Dataset not found: {DATA_PATH}")
#         return pd.DataFrame()

#     # -----------------------------
#     # Load Excel
#     # -----------------------------
#     df = pd.read_excel(DATA_PATH)

#     # Normalize column names
#     df.columns = [str(c).strip() for c in df.columns]

#     # Remove fully empty rows
#     df = df.dropna(how="all")

#     return df


# def detect_columns(df):
#     """
#     Auto-detect important columns from messy Excel sheets.
#     """

#     def find(names):
#         for col in df.columns:
#             for n in names:
#                 if n.lower() in col.lower():
#                     return col
#         return None

#     return {
#         "university": find(["institution", "university", "name"]),
#         "rank": find(["rank"]),
#         "subject": find(["subject", "field", "discipline"]),
#         "year": find(["year"]),
#         "country": find(["country", "territory", "location", "nation"]),
#         "region": find(["region"]),
#         "score": find(["score"])
#     }


# def clean_rank_column(df, rank_col):
#     """
#     Convert rank column safely into numeric.
#     Removes strings like 'Index', 'Rank', '-', etc.
#     """

#     if rank_col not in df.columns:
#         return df

#     # Force numeric conversion
#     df[rank_col] = pd.to_numeric(
#         df[rank_col],
#         errors="coerce"
#     )

#     # Drop rows where rank is NaN (bad rows / headers)
#     df = df.dropna(subset=[rank_col])

#     # Convert to integer if possible
#     df[rank_col] = df[rank_col].astype(int)

#     return df


# import pandas as pd
# import streamlit as st
# from pathlib import Path

# DATA_PATH = Path("data/2026 QS World University Rankings 1.3 (For qs.com).xlsx")

# @st.cache_data
# def load_qs_data():
#     if not DATA_PATH.exists():
#         st.error(f"Dataset not found: {DATA_PATH}")
#         return pd.DataFrame()

#     df = pd.read_excel(DATA_PATH)

#     # Normalize column names
#     df.columns = [c.strip() for c in df.columns]

#     return df


# def detect_columns(df):
#     def find(names):
#         for col in df.columns:
#             for n in names:
#                 if n.lower() in col.lower():
#                     return col
#         return None

#     return {
#         "university": find(["university", "institution", "school"]),
#         "rank": find(["rank"]),
#         "subject": find(["subject", "field", "discipline"]),
#         "year": find(["year"]),
#         "country": find(["country", "location"]),
#         "score": find(["score"])
#     }
```
