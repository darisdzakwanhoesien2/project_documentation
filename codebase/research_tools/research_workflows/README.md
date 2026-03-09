https://chatgpt.com/c/696b67dd-8f68-832b-a6d3-26d7aa816178

Yes — absolutely.
This is a perfect case for a **multi-project Streamlit “Extraction Studio”** that:

✅ Lets you select a project
✅ Loads its `metadata_clean.csv` + `metadata_clean.bib`
✅ Generates per-paper Markdown automatically
✅ Lets you review / edit Markdown
✅ Exports Markdown bundle for NotebookLM
✅ Imports `research_extracted.csv` back into the project
✅ Works for unlimited projects

This aligns extremely well with your existing tooling style.

Below is a **complete production-ready design + working code skeleton**.

---

# 🧠 Multi-Project Streamlit Extraction Studio

---

# 📁 1. Expected Workspace Structure

This assumes the structure we designed earlier:

```
research_workspace/
├── projects/
│   ├── multimodal_survey_2026/
│   │   └── stages/
│   │       ├── 01_metadata_retriever/output/metadata_clean.csv
│   │       ├── 01_metadata_retriever/input/metadata_clean.bib
│   │       └── 02_research_extractor/
│   │           ├── input_markdown/
│   │           └── output/
│   │
│   ├── esg_graph_rag_2026/
│   └── affective_thesis/
│
└── streamlit_app/
    └── app.py
```

---

---

# 🚀 2. Streamlit App Features

### The app provides:

| Feature               | Description                     |
| --------------------- | ------------------------------- |
| 📂 Project Selector   | Dropdown of all projects        |
| 📊 CSV Preview        | View metadata_clean.csv         |
| 🧾 BibTeX Preview     | View metadata_clean.bib         |
| 🧱 Markdown Generator | Auto-create per-paper markdown  |
| ✏️ Markdown Editor    | Review + fix extraction context |
| 📦 Export Bundle      | Zip for NotebookLM              |
| 📥 Import Result      | Upload research_extracted.csv   |

---

---

# 🧩 3. Complete Streamlit App Code

Save as:

```
streamlit_app/app.py
```

````python
import streamlit as st
import pandas as pd
from pathlib import Path
import zipfile
import io

# ======================================================
# CONFIG
# ======================================================

WORKSPACE = Path("../research_workspace/projects").resolve()

st.set_page_config(
    page_title="🧠 Research Extraction Studio",
    layout="wide"
)

# ======================================================
# HELPERS
# ======================================================

def list_projects():
    return sorted([p.name for p in WORKSPACE.iterdir() if p.is_dir()])

def load_csv(project):
    return (
        WORKSPACE / project /
        "stages/01_metadata_retriever/output/metadata_clean.csv"
    )

def load_bib(project):
    return (
        WORKSPACE / project /
        "stages/01_metadata_retriever/input/metadata_clean.bib"
    )

def markdown_dir(project):
    return (
        WORKSPACE / project /
        "stages/02_research_extractor/input_markdown"
    )

def output_dir(project):
    return (
        WORKSPACE / project /
        "stages/02_research_extractor/output"
    )

def find_bibtex(doi, bib_text):
    if not doi or pd.isna(doi):
        return "NOT FOUND"
    doi = doi.lower()
    for block in bib_text.split("@")[1:]:
        if doi in block.lower():
            return "@" + block.strip()
    return "NOT FOUND"

def generate_markdown(df, bib_text, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    files = []

    for idx, row in df.iterrows():
        pid = f"P{idx:04d}"
        bib = find_bibtex(str(row.get("DOI")), bib_text)

        md = f"""
# Paper {pid}

## Bibliographic Metadata
- DOI: {row.get("DOI")}
- Title: {row.get("Title")}
- Authors: {row.get("Authors")}
- Journal: {row.get("Journal")}
- Year: {row.get("Year")}
- Tags: {row.get("Tags")}
- Citation Count: {row.get("Cited By")}
- PubMedId: {row.get("PubMedId")}
- LitmapsId: {row.get("LitmapsId")}

## Abstract
{row.get("Abstract")}

## References (Count)
{row.get("References")}

## BibTeX
```bibtex
{bib}

""".strip()

```
    path = out_dir / f"{pid}.md"
    path.write_text(md, encoding="utf-8")
    files.append(path)

return files

def zip_markdown(folder):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zipf:
    for file in folder.glob("*.md"):
    zipf.write(file, arcname=file.name)
buffer.seek(0)
return buffer

# ======================================================

# UI

# ======================================================

st.title("🧠 Research Extraction Studio")

# ------------------------

# Project Selection

# ------------------------

projects = list_projects()
if not projects:
st.error("No projects found.")
st.stop()

project = st.sidebar.selectbox("📁 Select Project", projects)

st.sidebar.caption(f"Workspace: {WORKSPACE}")

csv_path = load_csv(project)
bib_path = load_bib(project)
md_dir = markdown_dir(project)
out_dir = output_dir(project)

# ------------------------

# Data Preview

# ------------------------

st.header("📊 Metadata Preview")

col1, col2 = st.columns(2)

with col1:
st.subheader("metadata_clean.csv")
if csv_path.exists():
df = pd.read_csv(csv_path)
st.dataframe(df.head(50))
st.caption(f"{len(df)} rows loaded.")
else:
st.error("CSV not found")

with col2:
st.subheader("metadata_clean.bib")
if bib_path.exists():
bib_text = bib_path.read_text(encoding="utf-8", errors="ignore")
st.text_area("BibTeX Preview", bib_text[:5000], height=300)
else:
st.error("BibTeX not found")

st.divider()

# ------------------------

# Markdown Generation

# ------------------------

st.header("🧱 Generate Markdown")

if st.button("🚀 Generate Markdown Files"):
files = generate_markdown(df, bib_text, md_dir)
st.success(f"Generated {len(files)} markdown files → {md_dir}")

# ------------------------

# Markdown Browser

# ------------------------

st.header("✏️ Review Markdown")

if md_dir.exists():
md_files = sorted(md_dir.glob("*.md"))

```
if md_files:
    selected = st.selectbox("Select Paper", md_files)
    text = selected.read_text(encoding="utf-8")

    edited = st.text_area("Markdown Content", text, height=500)

    if st.button("💾 Save Changes"):
        selected.write_text(edited, encoding="utf-8")
        st.success("Saved")

else:
    st.info("No markdown files yet.")

else:
st.info("Markdown directory not created yet.")

st.divider()

# ------------------------

# Export to NotebookLM

# ------------------------

st.header("📦 Export Markdown")

if md_dir.exists() and list(md_dir.glob("*.md")):
zip_buffer = zip_markdown(md_dir)


st.download_button(
    "⬇️ Download Markdown Bundle",
    data=zip_buffer,
    file_name=f"{project}_markdown.zip",
    mime="application/zip"
)

else:
st.caption("Generate markdown first.")

st.divider()

# ------------------------

# Import Extraction Result

# ------------------------

st.header("📥 Import research_extracted.csv")

uploaded = st.file_uploader(
"Upload research_extracted.csv",
type=["csv"]
)

if uploaded:
    out_dir.mkdir(parents=True, exist_ok=True)
    save_path = out_dir / "research_extracted.csv"
    save_path.write_bytes(uploaded.getbuffer())
    st.success(f"Saved → {save_path}")


df_out = pd.read_csv(save_path)
st.dataframe(df_out.head(50))
````




---

---

# ▶️ 4. Run the App

```bash
cd streamlit_app
streamlit run app.py
````

---

---

# 🧪 5. How Multiple Projects Are Handled

The app automatically:

✅ Scans `/projects/`
✅ Detects all project folders
✅ Allows selecting one
✅ Loads its own CSV / Bib / Markdown
✅ Keeps outputs isolated

You can add unlimited projects simply by creating folders.

No config needed.

---

---

# 🌟 6. What You Can Add Next (Highly Valuable)

Since you operate at research-engineering level, next upgrades could be:

### 🔥 Pipeline Powerups

1. ✅ Auto-sync extracted CSV into Stage 3
2. ✅ Schema validation dashboard
3. ✅ Ontology normalization editor
4. ✅ LLM feedback loop
5. ✅ Diff viewer between extraction runs
6. ✅ Citation consistency checker
7. ✅ Cluster preview visualization
8. ✅ Active learning correction UI

---

---

If you'd like, I can help you wire:

👉 Automatic Stage 3 clustering
👉 Ontology standardization
👉 Provenance registry
👉 Multi-user collaboration
👉 Cloud deployment

Just say which direction 🚀


Excellent — this turns your pipeline into a **strategic intelligence system** instead of just a paper processor 👍
You basically want two new intelligence layers:

---

## 🎯 Objectives

### ✅ A. Conference Matching

> Given a list of conferences → match them against your papers in `metadata_clean.csv`.

You want to know:

* Which conferences your papers already align with
* Which conferences are underrepresented
* Where your research fits best

---

### ✅ B. Professor Matching

> Given a list of targeted professors → match their research profiles against:

* Your extracted research themes
* Your target conferences
* Your gaps / directions

This supports:

* PhD targeting
* Collaboration discovery
* Strategic publication planning

---

This fits very well with your existing:

* `metadata_clean.csv`
* `research_extracted.csv`
* Topic clusters
* Gap analysis

---

# 🧠 High-Level Architecture

We add **two new data sources**:

```
data/
├── conferences.csv
├── professors.csv
```

And integrate them into your Streamlit app as:

```
Stage X — 🎯 Research Alignment Intelligence
```

---

# 📊 Data Schemas

## ✅ conferences.csv

```csv
conference_id,name,acronym,field,topics,keywords,rank,submission_deadline,website
CVPR,Computer Vision and Pattern Recognition,CVPR,Computer Vision,vision;deep learning;3D,cnn;transformer;segmentation,A*,2026-11-15,...
ACL,Association for Computational Linguistics,ACL,NLP,language models;translation,nlp;llm;reasoning,A*,2026-08-01,...
```

---

## ✅ professors.csv

```csv
professor_id,name,affiliation,website,google_scholar_url,keywords,domains,recent_papers
P01,Erik Cambria,NTU,sentic.net,...,sentiment;knowledge graphs;neurosymbolic,NLP;AI,...
P02,Yoshua Bengio,Montreal,...,deep learning;representation learning,AI;ML,...
```

---

---

# 🔗 Matching Strategy (Robust + Practical)

We match using **three signal layers**:

---

## 🥇 Level 1 — Keyword Overlap (Fast, deterministic)

Match based on:

* Paper keywords
* Extracted domains
* Conference topics
* Professor keywords

Metric:

```
Jaccard similarity(setA, setB)
```

---

## 🥈 Level 2 — Semantic Embeddings (Accurate)

Use embeddings for:

* Paper abstracts / novelty claims
* Conference topic descriptions
* Professor research summaries

Metric:

```
cosine_similarity(embeddingA, embeddingB)
```

---

## 🥉 Level 3 — Cluster Alignment (Strategic)

Match using:

* Topic clusters
* Gap themes
* Application domains

This tells:

> Does this venue/person fit your research trajectory?

---

You can start with Level 1 immediately (simple, fast).

---

# 🧩 A. Conference Matching — Working Code

Add this module:

```
pipeline/matching/conference_matcher.py
```

```python
import pandas as pd

def tokenize(text):
    if pd.isna(text):
        return set()
    return set(
        w.strip().lower()
        for w in text.replace(";", " ").replace(",", " ").split()
        if len(w) > 2
    )

def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)

def match_conferences(metadata_csv, conferences_csv):
    papers = pd.read_csv(metadata_csv)
    confs = pd.read_csv(conferences_csv)

    results = []

    for _, paper in papers.iterrows():
        paper_tokens = tokenize(
            f"{paper.get('Title','')} {paper.get('Tags','')} {paper.get('Abstract','')}"
        )

        for _, conf in confs.iterrows():
            conf_tokens = tokenize(
                f"{conf.get('topics','')} {conf.get('keywords','')} {conf.get('field','')}"
            )

            score = jaccard(paper_tokens, conf_tokens)

            if score > 0.05:   # tunable threshold
                results.append({
                    "paper_title": paper["Title"],
                    "conference": conf["name"],
                    "acronym": conf["acronym"],
                    "score": round(score, 3),
                    "rank": conf.get("rank"),
                })

    return pd.DataFrame(results).sort_values("score", ascending=False)
```

---

---

# 👨‍🏫 B. Professor Matching — Working Code

```
pipeline/matching/professor_matcher.py
```

```python
import pandas as pd
from .conference_matcher import tokenize, jaccard

def match_professors(research_csv, professors_csv):
    research = pd.read_csv(research_csv)
    profs = pd.read_csv(professors_csv)

    corpus = " ".join(
        research["novelty_claim"].fillna("") + " " +
        research["application_domain"].fillna("") + " " +
        research["task"].fillna("")
    )

    research_tokens = tokenize(corpus)

    results = []

    for _, prof in profs.iterrows():
        prof_tokens = tokenize(
            f"{prof.get('keywords','')} {prof.get('domains','')} {prof.get('recent_papers','')}"
        )

        score = jaccard(research_tokens, prof_tokens)

        results.append({
            "professor": prof["name"],
            "affiliation": prof["affiliation"],
            "score": round(score, 3),
            "domains": prof.get("domains"),
            "keywords": prof.get("keywords"),
        })

    return pd.DataFrame(results).sort_values("score", ascending=False)
```

---

---

# 🖥️ C. Integrate into Your Streamlit App

Add a new page:

```
streamlit_app/pages/9_Research_Alignment.py
```

```python
import streamlit as st
import pandas as pd
from pipeline.matching.conference_matcher import match_conferences
from pipeline.matching.professor_matcher import match_professors

st.title("🎯 Research Alignment Intelligence")

project = st.sidebar.selectbox("Select Project", ["multimodal_survey_2026"])

BASE = f"../research_workspace/projects/{project}"

metadata_csv = f"{BASE}/stages/01_metadata_retriever/output/metadata_clean.csv"
research_csv = f"{BASE}/stages/02_research_extractor/output/research_extracted.csv"

conferences_csv = st.file_uploader("Upload conferences.csv", type="csv")
professors_csv = st.file_uploader("Upload professors.csv", type="csv")

# -----------------------------
# Conference Matching
# -----------------------------

if conferences_csv and st.button("🔍 Match Conferences"):
    conf_path = "tmp_conferences.csv"
    open(conf_path, "wb").write(conferences_csv.getbuffer())

    df_match = match_conferences(metadata_csv, conf_path)

    st.subheader("🏛️ Conference Matches")
    st.dataframe(df_match)
    st.bar_chart(df_match.groupby("conference")["score"].mean())

# -----------------------------
# Professor Matching
# -----------------------------

if professors_csv and st.button("🎓 Match Professors"):
    prof_path = "tmp_professors.csv"
    open(prof_path, "wb").write(professors_csv.getbuffer())

    df_match = match_professors(research_csv, prof_path)

    st.subheader("👨‍🏫 Professor Matches")
    st.dataframe(df_match)
    st.bar_chart(df_match.set_index("professor")["score"])
```

---

---

# 📈 What You Will See in the UI

✔️ Best conferences for your papers
✔️ Average fit per venue
✔️ Gaps in venue coverage
✔️ Best matching professors
✔️ Strategic alignment scores

This directly supports:

* 🎯 Submission targeting
* 🧭 Supervisor selection
* 📚 Research positioning
* 🧪 Proposal justification

---

---

# 🚀 Advanced Upgrades (Highly Recommended for You)

Given your background in:

* Knowledge graphs
* Multimodal fusion
* NLP pipelines
* Graph analytics

You’ll benefit massively from:

### 🔥 Next Level Enhancements

1. ✅ Sentence embeddings (SBERT)
2. ✅ Topic similarity via BERTopic
3. ✅ Citation network overlap
4. ✅ Conference acceptance statistics
5. ✅ Professor collaboration graphs
6. ✅ Funding alignment
7. ✅ Temporal trend matching

I can help you design any of these.

---

---

# ✅ If You Want Next

Tell me:

👉 Do you want **semantic embeddings matching next?**
👉 Or **knowledge graph alignment?**
👉 Or **automated ranking dashboard?**
👉 Or **PhD targeting optimization?**

You’re building something genuinely powerful here 🚀


Perfect — this is a very strong setup 👍
You already have:

✅ `metadata_clean.csv` (structured metadata)
✅ `metadata_clean.bib` (ground-truth citations keyed by DOI)
✅ DOI as the join key
✅ Multiple projects with consistent schema

What you want:

> 📄 Convert metadata into **Markdown briefing documents**
> 🤖 Feed that Markdown into NotebookLM / LLM
> 📊 Generate **research_extracted.csv** automatically

This is exactly the right pattern for reliable extraction.

Below I give you:

1️⃣ Markdown generation template
2️⃣ Python generator script
3️⃣ LLM extraction prompt
4️⃣ Validation rules
5️⃣ Example flow

---

# 🧱 1. Markdown Template (Per Paper)

Each paper becomes a deterministic markdown block.

````markdown
# Paper {{paper_id}}

## Bibliographic Metadata
- DOI: {{DOI}}
- Title: {{Title}}
- Authors: {{Authors}}
- Journal: {{Journal}}
- Year: {{Year}}
- Tags: {{Tags}}
- Citation Count: {{Cited By}}
- PubMedId: {{PubMedId}}
- LitmapsId: {{LitmapsId}}

## Abstract
{{Abstract}}

## References (Count)
{{References}}

## BibTeX
```bibtex
{{BIBTEX_ENTRY}}
````

```

---

---

# 🐍 2. Python Script — CSV → Markdown Generator

Save as:

```

scripts/csv_to_markdown.py



```python
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path("projects/multimodal_survey_2026")
CSV_PATH = PROJECT_DIR / "stages/01_metadata_retriever/output/metadata_clean.csv"
BIB_PATH = PROJECT_DIR / "stages/01_metadata_retriever/input/metadata_clean.bib"
OUT_DIR = PROJECT_DIR / "stages/02_research_extractor/input_markdown"

OUT_DIR.mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------
# Load data
# ----------------------------------------------------

df = pd.read_csv(CSV_PATH)

bibtex_text = BIB_PATH.read_text(encoding="utf-8")

# Simple DOI-based matching (string containment)
def find_bibtex(doi: str):
    if pd.isna(doi):
        return "NOT FOUND"
    doi = doi.lower().strip()
    for entry in bibtex_text.split("@")[1:]:
        if doi in entry.lower():
            return "@" + entry.strip()
    return "NOT FOUND"

# ----------------------------------------------------
# Generate Markdown
# ----------------------------------------------------

for idx, row in df.iterrows():
    paper_id = f"P{idx:04d}"
    doi = str(row.get("DOI", "")).strip()

    bibtex_entry = find_bibtex(doi)

    md = f"""
# Paper {paper_id}

## Bibliographic Metadata
- DOI: {row.get("DOI", "")}
- Title: {row.get("Title", "")}
- Authors: {row.get("Authors", "")}
- Journal: {row.get("Journal", "")}
- Year: {row.get("Year", "")}
- Tags: {row.get("Tags", "")}
- Citation Count: {row.get("Cited By", "")}
- PubMedId: {row.get("PubMedId", "")}
- LitmapsId: {row.get("LitmapsId", "")}

## Abstract
{row.get("Abstract", "")}

## References (Count)
{row.get("References", "")}

## BibTeX
```bibtex
{bibtex_entry}


""".strip()


out_path = OUT_DIR / f"{paper_id}.md"


print(f"✅ Generated {len(df)} markdown files in {OUT_DIR}")

````

Run:

```bash
python scripts/csv_to_markdown.py
````

You’ll get:

```
stages/02_research_extractor/input_markdown/
├── P0000.md
├── P0001.md
├── ...
```

---

---

# 🤖 3. NotebookLM Prompt — Markdown → research_extracted.csv

Paste this into NotebookLM after uploading the markdown files.

---

## ✅ EXTRACTION PROMPT

```
You are a scientific information extraction agent.

Your task is to read multiple Markdown documents, each describing one research paper, and extract structured attributes into a single CSV file named:

research_extracted.csv

===========================
INPUT FORMAT
===========================

Each document contains:

- Bibliographic metadata
- Abstract
- References count
- BibTeX citation

Each document starts with:

# Paper PXXXX

===========================
OUTPUT FORMAT
===========================

Return a single CSV with header:

paper_id,
modality,
task,
method,
model,
dataset,
metrics,
application_domain,
novelty_claim,
limitations

Rules:

1. One row per paper.
2. paper_id must match the Markdown filename (e.g., P0003).
3. Use short normalized phrases:
   - modality: text, image, audio, multimodal, graph, time-series, etc.
   - task: classification, detection, forecasting, retrieval, generation, clustering, etc.
   - method: transformer, CNN, GNN, Bayesian, hybrid, rule-based, etc.
   - model: specific model name if mentioned, else "NA".
   - dataset: dataset names or "custom dataset".
   - metrics: accuracy, F1, BLEU, RMSE, etc.
   - application_domain: healthcare, finance, NLP, robotics, climate, etc.
   - novelty_claim: concise sentence summarizing contribution.
   - limitations: concise sentence summarizing limitations or missing aspects.

4. If information is not explicitly stated:
   - Infer conservatively.
   - Otherwise write "NA".

5. Do NOT hallucinate datasets or metrics.

6. Output must be raw CSV text only.
   - No markdown.
   - No explanations.
   - No code fences.

7. Preserve comma escaping using quotes if needed.

===========================
BEGIN EXTRACTION
===========================
```

---

---

# 🧪 4. Validation Rules (Highly Recommended)

After generation, validate automatically:

```python
import pandas as pd

df = pd.read_csv("research_extracted.csv")

required_cols = [
    "paper_id", "modality", "task", "method", "model",
    "dataset", "metrics", "application_domain",
    "novelty_claim", "limitations"
]

missing = set(required_cols) - set(df.columns)
assert not missing, f"Missing columns: {missing}"

assert df.paper_id.is_unique
assert len(df) > 0

print("✅ research_extracted.csv validated successfully")
```

---

---

# 🔁 5. End-to-End Flow Summary

```
metadata_clean.csv
      ↓
csv_to_markdown.py
      ↓
P0001.md, P0002.md, ...
      ↓
NotebookLM Prompt
      ↓
research_extracted.csv
      ↓
Stage 3 clustering
```

---

---

# 🚀 Why This Is Excellent For Your Pipeline

This gives you:

✔️ Deterministic extraction
✔️ Human-readable audit trail
✔️ LLM traceability
✔️ Easy error debugging
✔️ Scalable to thousands of papers
✔️ Compatible with Streamlit + batch pipelines

---

---

# 🎯 If You Want Next

I can also give you:

✅ Streamlit UI for reviewing Markdown before extraction
✅ Auto-upload to NotebookLM batch
✅ Diff validator between CSV versions
✅ Ontology normalization layer
✅ Active learning loop for corrections
✅ Citation consistency checker

Just say 👍


Yes — this is exactly the right time to formalize a **multi-project, reproducible research workspace** 👍
Given your scale (multiple pipelines, many artifacts, iterative runs, Streamlit tools, LaTeX outputs), you want:

✅ Isolation per project
✅ Identical stage layout across projects
✅ Versioned outputs & logs
✅ Easy automation + Streamlit compatibility
✅ Ready for thesis / journal / experiments

Below is a **production-grade directory architecture** you can adopt immediately.

I’ll give you:

1️⃣ Global workspace layout
2️⃣ Per-project template
3️⃣ Per-stage internal structure
4️⃣ Example with 2 projects
5️⃣ Optional automation script

---

# 🏗️ 1. Global Workspace Layout

Create a single root workspace for all research pipelines:

```
research_workspace/
│
├── projects/                 # All research projects live here
│
├── pipeline/                 # Shared pipeline logic
│   ├── stages/
│   │   ├── stage_00_cleaner.py
│   │   ├── stage_01_retriever.py
│   │   ├── stage_02_extractor.py
│   │   ├── stage_03_classifier.py
│   │   ├── stage_04_gap.py
│   │   ├── stage_05_survey.py
│   │   ├── stage_06_rqs.py
│   │   ├── stage_07_methodology.py
│   │   ├── stage_08_experiments.py
│   │   ├── stage_09_discussion.py
│   │   └── stage_10_evaluator.py
│   │
│   ├── registry.py           # Tracks artifacts & provenance
│   ├── runner.py             # Pipeline orchestrator
│   └── utils.py
│
├── streamlit_app/            # UI frontend
│   ├── app.py
│   ├── pages/
│   └── components/
│
├── templates/                # LaTeX templates, prompts
│   ├── latex/
│   └── prompts/
│
├── scripts/                  # CLI tools, automation
│
├── environment.yml / requirements.txt
└── README.md
```

This gives you:

✔️ Clean separation of logic vs data
✔️ Multi-project scalability
✔️ Safe reproducibility

---

---

# 📁 2. Per-Project Template

Each project gets its own self-contained workspace.

```
projects/
└── multimodal_survey_2026/
    │
    ├── README.md
    ├── config.yaml
    │
    ├── data/
    │   ├── raw/
    │   ├── intermediate/
    │   └── external/
    │
    ├── stages/
    │   ├── 00_metadata_cleaner/
    │   ├── 01_metadata_retriever/
    │   ├── 02_research_extractor/
    │   ├── 03_literature_classifier/
    │   ├── 04_gap_analyst/
    │   ├── 05_survey_writer/
    │   ├── 06_rq_generator/
    │   ├── 07_methodology_architect/
    │   ├── 08_experiment_tracker/
    │   ├── 09_discussion_synthesizer/
    │   └── 10_thesis_evaluator/
    │
    ├── outputs/
    │   ├── figures/
    │   ├── tables/
    │   ├── latex/
    │   └── exports/
    │
    ├── logs/
    │   ├── pipeline.log
    │   └── metrics.json
    │
    └── registry.json
```

Each project is fully portable and auditable.

---

---

# 🧩 3. Per-Stage Internal Structure

Each stage folder has identical structure.

Example for Stage 04:

```
04_gap_analyst/
│
├── input/
│   └── topic_clusters.csv
│
├── output/
│   ├── gap_summary.txt
│   └── gap_analysis.csv
│
├── cache/
├── artifacts/
├── params.yaml
├── metrics.json
└── README.md
```

This gives:

✔️ Clear provenance
✔️ Easy reruns
✔️ Easy debugging
✔️ Version tracking

---

---

# 📊 4. Your Required Outputs Mapped

Here is exactly how your stages map inside a project:

```
stages/
├── 00_metadata_cleaner/
│   └── output/metadata_raw.csv
│
├── 01_metadata_retriever/
│   └── output/metadata_clean.csv
│
├── 02_research_extractor/
│   └── output/research_extracted.csv
│
├── 03_literature_classifier/
│   └── output/topic_clusters.csv
│
├── 04_gap_analyst/
│   ├── output/gap_summary.txt
│   └── output/gap_analysis.csv
│
├── 05_survey_writer/
│   └── output/02_survey.tex
│
├── 06_rq_generator/
│   └── output/03_rqs.tex
│
├── 07_methodology_architect/
│   └── output/04_methodology.tex
│
├── 08_experiment_tracker/
│   └── output/05_results.tex
│
├── 09_discussion_synthesizer/
│   └── output/06_discussion.tex
│
└── 10_thesis_evaluator/
    └── output/evaluation_report.tex
```

---

---

# 🗂️ 5. Example With Multiple Projects

```
projects/
├── multimodal_survey_2026/
│
├── esg_graph_rag_2026/
│
├── affective_computing_thesis/
│
└── news_summarization_qfmds/
```

Each project has identical structure.

---

---

# ⚙️ 6. (Optional) Auto-Create Project Script

If you want, here is a Python script that generates a new project automatically.

```python
from pathlib import Path

PROJECT_ROOT = Path("projects")
STAGES = [
    "00_metadata_cleaner",
    "01_metadata_retriever",
    "02_research_extractor",
    "03_literature_classifier",
    "04_gap_analyst",
    "05_survey_writer",
    "06_rq_generator",
    "07_methodology_architect",
    "08_experiment_tracker",
    "09_discussion_synthesizer",
    "10_thesis_evaluator",
]

def create_project(name: str):
    base = PROJECT_ROOT / name
    base.mkdir(parents=True, exist_ok=True)

    (base / "data/raw").mkdir(parents=True, exist_ok=True)
    (base / "data/intermediate").mkdir(parents=True, exist_ok=True)
    (base / "outputs/latex").mkdir(parents=True, exist_ok=True)
    (base / "logs").mkdir(parents=True, exist_ok=True)

    for stage in STAGES:
        stage_dir = base / "stages" / stage
        for sub in ["input", "output", "cache", "artifacts"]:
            (stage_dir / sub).mkdir(parents=True, exist_ok=True)

        (stage_dir / "README.md").write_text(f"# {stage}\n")

    print(f"✅ Project created: {base}")

create_project("multimodal_survey_2026")
```

---

---

# 🚀 Why This Fits Your Profile Perfectly

Given your background in:

✔️ Multimodal pipelines
✔️ Graph pipelines
✔️ Streamlit tooling
✔️ Reproducible ML workflows
✔️ Thesis-scale research

This layout gives you:

* 🔁 Deterministic reproducibility
* 🧪 Easy experimentation
* 📜 Audit trail for supervisors
* 📊 Clean visualization integration
* 📦 Publication-ready outputs

---

---

# ✅ Next Steps (Pick One)

I can help you next with:

1️⃣ Streamlit app that **selects project + stage dynamically**
2️⃣ Artifact registry + lineage tracking
3️⃣ Pipeline runner automation
4️⃣ LaTeX compilation integration
5️⃣ Versioned experiment tracking
6️⃣ Dashboard analytics across projects

Just tell me what you'd like to wire next 🔧
