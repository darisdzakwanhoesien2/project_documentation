# 📦 Full Code Dump — `esg_project/esg_dashboard`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
pdf_text_analytics_app/
│
├── app.py                             # Main Streamlit entry point
│
├── components/                        # Streamlit UI components (modular views)
│   ├── pdf_viewer.py                  # Renders the PDF file in the app
│   ├── text_viewer.py                 # Shows extracted text (paged)
│   ├── pagination_controls.py         # Navigation buttons, page slider, etc.
│   ├── upload_panel.py                # File upload logic (PDF + CSV)
│   ├── sidebar_settings.py            # Font size, theme, layout toggles
│   ├── extraction_quality.py          # Heatmap + completeness visualization
│   ├── keyword_visuals.py             # Keyword search + frequency heatmap
│   ├── wordcloud_visuals.py           # Page-level and full-doc word clouds
│   ├── ner_visuals.py                 # Named Entity Recognition highlight view
│   ├── sentiment_visuals.py           # Sentiment trendlines
│   ├── topic_visuals.py               # Topic modeling (LDA/BERTopic)
│   ├── similarity_visuals.py          # Embedding clustering + similarity maps
│   ├── comparison_view.py             # OCR–NLP text comparison diff
│   ├── dashboard_summary.py           # Combined analytics dashboard
│   ├── report_generator.py            # Exports analytics as HTML/PDF
│   └── annotation_panel.py            # (Later) interactive text corrections
│
├── utils/                             # Helper functions, utilities
│   ├── data_loader.py                 # Load CSV, parse PDF, validate files
│   ├── state_manager.py               # Manage session state (current page, prefs)
│   ├── visuals.py                     # Shared visualization helpers (Altair, Plotly)
│   ├── text_processing.py             # Tokenization, keyword counting, etc.
│   ├── ner_utils.py                   # Entity extraction helpers (spaCy)
│   ├── sentiment_utils.py             # Sentiment analysis functions
│   ├── topic_utils.py                 # Topic modeling pipeline
│   ├── similarity_utils.py            # Embedding + clustering helpers
│   ├── export_utils.py                # Save/export CSV/JSON/HTML reports
│   └── layout_utils.py                # Layout, spacing, and theme utilities
│

│
├── models/                            # (Optional) ML/NLP models
│   ├── spacy_model/                   # Cached spaCy model for NER
│   ├── sentiment_model/               # Finetuned transformer (if used)
│   └── topic_model/                   # BERTopic/LDA model artifacts
│
├── assets/                            # Static assets for UI (icons, CSS, etc.)
│   ├── styles.css
│   └── icons/
│
└── requirements.txt                   # Python dependencies

│
├── data/                              # Local demo data
│   ├── sample.pdf
│   ├── sample_text.csv
│   └── demo_results/                  # Cached analytics and results

│   ├── documents/                          # All PDF files live here
│   │   ├── report_a.pdf
│   │   ├── report_b.pdf
│   │   ├── esg_policy.pdf
│   │   └── research_study.pdf
│   │
│   ├── extracted_text/                     # Corresponding CSVs for each PDF
│   │   ├── report_a_text.csv
│   │   ├── report_b_text.csv
│   │   ├── esg_policy_text.csv
│   │   └── research_study_text.csv
│   │
│   ├── analytics_cache/                    # Optional: precomputed visualizations, embeddings, etc.
│   │   ├── report_a_summary.json
│   │   ├── esg_policy_topics.json
│   │   └── embeddings.pkl
│   │
│   └── metadata/                           # Optional: global or per-document metadata
│       ├── documents_overview.csv
│       └── extraction_config.json

| Folder                  | Purpose                           | Example Files                              |
| ----------------------- | --------------------------------- | ------------------------------------------ |
| `data/documents/`       | Original PDFs                     | `report_a.pdf`, `esg_policy.pdf`           |
| `data/extracted_text/`  | Page-level extracted text (CSV)   | `report_a_text.csv`, `esg_policy_text.csv` |
| `data/analytics_cache/` | Cached embeddings, JSON summaries | `report_a_summary.json`                    |
| `data/metadata/`        | Document metadata and configs     | `documents_overview.csv`, `config.json`    |


Schema for sample_text.csv

page_number,extracted_text,char_count,word_count,confidence,sentiment,dominant_topic,entities,keywords
1,"Climate change poses significant risks to financial stability. The European Union’s Green Deal emphasizes carbon neutrality by 2050.",156,22,0.97,0.45,"Climate Policy","ORG:European Union;POLICY:Green Deal","climate,green deal,carbon neutrality"
2,"Companies must disclose ESG-related risks and impacts in their annual sustainability reports.",109,15,0.91,0.10,"Corporate Reporting","ORG:Companies;CONCEPT:ESG","esg,risk,disclosure"
3,"The transition to renewable energy requires policy alignment across regions and industries.",118,17,0.95,0.52,"Energy Transition","SECTOR:Energy;CONCEPT:Renewable","renewable,policy,alignment"

| Column Name      | Type   | Description                                           |
| ---------------- | ------ | ----------------------------------------------------- |
| `page_number`    | int    | Page index starting from 1                            |
| `extracted_text` | string | Full extracted text for that page                     |
| `char_count`     | int    | Length of extracted text (helps detect missing pages) |
| `word_count`     | int    | Count of words in extracted text                      |
| `confidence`     | float  | Extraction confidence (0–1 or 0–100)                  |
| `sentiment`      | float  | Sentiment score (−1 = negative, +1 = positive)        |
| `dominant_topic` | string | Main topic assigned via topic modeling                |
| `entities`       | string | JSON or semicolon-separated list of NER entities      |
| `keywords`       | string | Comma-separated top keywords (optional)               |

Schema for data/metadata/documents_overview.csv
🧠 3. Optional: Metadata File for Tracking (Optional But Very Useful)

| document_name      | pages | processed_date | model_version | avg_confidence | source         |
| ------------------ | ----- | -------------- | ------------- | -------------- | -------------- |
| report_a.pdf       | 12    | 2025-10-28     | v1.0          | 0.94           | local          |
| esg_policy.pdf     | 8     | 2025-11-01     | v1.2          | 0.91           | EU Database    |
| research_study.pdf | 15    | 2025-11-03     | v1.1          | 0.88           | Kaggle Dataset |
# esg_dashboard
```

## 📁 `app.py`

```python
import streamlit as st
from components import upload_panel, pdf_viewer, text_viewer, pagination_controls
from components import dashboard_summary

def main():
    st.set_page_config(page_title="PDF Text Analytics", layout="wide")

    st.sidebar.title("Controls")
    pdf_file, csv_file = upload_panel.render()

    if pdf_file and csv_file:
        pagination_controls.render()
        col1, col2 = st.columns([1, 1])
        with col1:
            pdf_viewer.render(pdf_file)
        with col2:
            csv_file.seek(0) # Reset file pointer
            text_viewer.render(csv_file)

        st.markdown("---")
        csv_file.seek(0) # Reset file pointer again for dashboard_summary
        dashboard_summary.render(csv_file)

if __name__ == "__main__":
    main()
```

## 📁 `components/dashboard_summary.py`

```python
import streamlit as st
from components import extraction_quality, keyword_visuals, wordcloud_visuals

def render(csv_file):
    st.subheader("📊 Analytics Dashboard")
    tabs = st.tabs(["Extraction Quality", "Keywords", "Word Cloud"])
    
    with tabs[0]:
        extraction_quality.render(csv_file)
    with tabs[1]:
        keyword_visuals.render(csv_file)
    with tabs[2]:
        wordcloud_visuals.render(csv_file)
```

## 📁 `components/extraction_quality.py`

```python
import streamlit as st

def render(csv_file):
    st.write("Extraction Quality component goes here.")
```

## 📁 `components/keyword_visuals.py`

```python
import streamlit as st

def render(csv_file):
    st.write("Keyword Visuals component goes here.")
```

## 📁 `components/pagination_controls.py`

```python
import streamlit as st

def render():
    st.sidebar.subheader("Navigation")

    # Initialize session state variables if they don't exist
    if "current_page" not in st.session_state:
        st.session_state["current_page"] = 1
    if "total_pages" not in st.session_state:
        st.session_state["total_pages"] = 10 # Default or calculate based on content

    current_page = st.session_state["current_page"]
    total_pages = st.session_state["total_pages"]

    col1, col2, col3 = st.sidebar.columns([1, 2, 1])
    if col1.button("◀ Previous") and current_page > 1:
        st.session_state["current_page"] -= 1
    col2.markdown(f"**Page {current_page}/{total_pages}**")
    if col3.button("Next ▶") and current_page < total_pages:
        st.session_state["current_page"] += 1
```

## 📁 `components/pdf_viewer.py`

```python
import streamlit as st
import base64

# Optional dependency for better PDF rendering in deployed apps
try:
    from streamlit_pdf_viewer import pdf_viewer
    HAS_PDF_VIEWER = True
except ImportError:
    HAS_PDF_VIEWER = False


def render(pdf_file):
    if not pdf_file:
        st.info("Please upload a PDF file to view.")
        return

    # Read the PDF file bytes
    pdf_bytes = pdf_file.read()

    # Always provide a download option
    st.download_button(
        label="📄 Download PDF",
        data=pdf_bytes,
        file_name=pdf_file.name if hasattr(pdf_file, "name") else "document.pdf",
        mime="application/pdf",
        use_container_width=True
    )

    # --- Option 1: Use Streamlit PDF Viewer if available ---
    if HAS_PDF_VIEWER:
        st.caption("Using Streamlit PDF Viewer (recommended for hosted apps)")
        pdf_viewer(pdf_bytes)
        return

    # --- Option 2: Try inline iframe (local base64 rendering) ---
    try:
        base64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")

        # Warn if file is too large for data URI
        if len(base64_pdf) > 5 * 1024 * 1024:
            st.warning("PDF too large to embed directly in browser. Use the download button above instead.")
            return

        # Embed PDF inline
        pdf_display = f"""
        <iframe 
            src="data:application/pdf;base64,{base64_pdf}" 
            width="100%" 
            height="800" 
            type="application/pdf"
            style="border:none;"
        ></iframe>
        """
        st.markdown(pdf_display, unsafe_allow_html=True)

    except Exception as e:
        # --- Option 3: Fallback message ---
        st.error(f"Unable to render PDF inline. Reason: {str(e)}")
        st.info("Click 'Download PDF' above to open it locally.")
```

## 📁 `components/text_viewer.py`

```python
import streamlit as st
import pandas as pd

def render(csv_file):
    df = pd.read_csv(csv_file)
    current_page = st.session_state.get("current_page", 1)
    page_data = df[df["page_number"] == current_page]

    st.subheader(f"Page {current_page}")
    if not page_data.empty:
        st.text_area("Extracted Text", page_data["extracted_text"].iloc[0], height=700)
    else:
        st.warning("No text available for this page.")
```

## 📁 `components/upload_panel.py`

```python
import streamlit as st
import pandas as pd

def render():
    pdf_file = st.file_uploader("Upload PDF", type=["pdf"])
    csv_file = st.file_uploader("Upload Extracted Text (CSV)", type=["csv"])
    
    if csv_file:
        df = pd.read_csv(csv_file)
        if "page_number" not in df.columns or "extracted_text" not in df.columns:
            st.error("CSV must include 'page_number' and 'extracted_text' columns.")
            return None, None
    
    return pdf_file, csv_file
```

## 📁 `components/wordcloud_visuals.py`

```python
import streamlit as st

def render(csv_file):
    st.write("Wordcloud Visuals component goes here.")
```

## 📁 `requirements.txt`

```
streamlit
pandas
plotly
altair
PyMuPDF
wordcloud
spacy
sentence-transformers
scikit-learn
textdistance
weasyprint
```

## 📁 `utils/data_loader.py`

```python
import os
import pandas as pd

DATA_DIR = "data/extracted_text"
PDF_DIR = "data/documents"

def list_available_documents():
    pdfs = [f for f in os.listdir(PDF_DIR) if f.endswith(".pdf")]
    csvs = [f.replace("_text.csv", ".pdf") for f in os.listdir(DATA_DIR)]
    matched = [p for p in pdfs if p in csvs]
    return matched

def load_document_data(pdf_name):
    base_name = pdf_name.replace(".pdf", "")
    csv_path = os.path.join(DATA_DIR, f"{base_name}_text.csv")
    pdf_path = os.path.join(PDF_DIR, pdf_name)

    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"No matching CSV found for {pdf_name}")
    
    df = pd.read_csv(csv_path)
    return pdf_path, df
```
