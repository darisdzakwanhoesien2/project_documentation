# 📦 Full Code Dump — `tools/html_json_to_python_generator`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
# html_json_to_python_generator

https://chatgpt.com/c/696cf726-c81c-8326-ab14-ac5fea122f0f

Yes — I remember this 👍
You built a **Streamlit pipeline that ingests HTML → designs extraction logic → generates Python parsers → outputs structured JSON**. This fits very well with all the tooling you’ve been building recently (HTML scraper cache, JSON entity extractor, schema mapping, etc.).

Let me restate the goal clearly and then propose a **clean, production-ready architecture + concrete Streamlit implementation pattern** you can evolve.

---

# 🎯 Objective (What your tool really does)

> **Automatically generate reusable Python extraction scripts that convert raw HTML pages into structured JSON.**

Instead of hand-coding BeautifulSoup logic every time, the app lets you:

1. Load HTML samples (cached or uploaded)
2. Visually inspect the DOM
3. Define what fields you want (schema)
4. Select CSS / XPath selectors
5. Test extraction live
6. Auto-generate a Python parser script
7. Save + reuse the script in pipelines

This is basically a **Low-Code HTML → JSON Parser Generator**.

---

# 🧱 Recommended Architecture

```
tools/
 └── html_parser_builder/
     ├── app.py                      (Streamlit entry)
     ├── pages/
     │    ├── 1_HTML_Viewer.py
     │    ├── 2_Schema_Designer.py
     │    ├── 3_Selector_Tester.py
     │    ├── 4_Code_Generator.py
     │    └── 5_Run_Parser.py
     ├── utils/
     │    ├── html_loader.py
     │    ├── selector_engine.py
     │    ├── code_generator.py
     │    └── json_validator.py
     ├── data/
     │    ├── html/
     │    ├── schemas/
     │    ├── parsers/
     │    └── outputs/
```

Yes 👍
Let’s build a **complete, runnable Streamlit app** that:

> ✅ Loads HTML
> ✅ Lets you define extraction schema
> ✅ Tests CSS selectors live
> ✅ Auto-generates a Python parser script
> ✅ Executes the generated parser
> ✅ Exports JSON

This will run as a **single Streamlit app** first (easy to maintain), and you can split into pages later.

---

# 🗂️ Project Structure

Create this folder:

```
html_parser_builder/
 ├── app.py
 ├── data/
 │    ├── html/
 │    ├── parsers/
 │    └── outputs/
 └── requirements.txt
```

---

# 📦 requirements.txt

```
streamlit
beautifulsoup4
pandas
```

Install:

```bash
pip install -r requirements.txt
```

---

# ✅ app.py  (FULL WORKING CODE)

Copy everything below into `app.py`.

```python

```

---

# ▶️ How to Run

```bash
cd html_parser_builder
streamlit run app.py
```

---

# 🧪 Example Usage

1. Upload an HTML file (or paste HTML)
2. Go to **Define Schema**

   ```
   field: university_name
   selector: h1
   attr: text
   postprocess: 
   ```
3. Test selectors
4. Generate parser
5. Run parser → JSON output

---

# 🚀 Next Enhancements (Optional)

Since you’re already building large pipelines, we can easily add:

✅ Batch processing of multiple HTML
✅ Save/load schema presets
✅ Auto selector suggestion
✅ XPath support
✅ Entity normalization integration
✅ Direct pipeline export into your scraping tools

Just say which one you want next 😄


---

# 🧩 Core Data Model

This is the heart of everything.

```python
ExtractionSpec = {
    "name": "university_profile",
    "base_url": "https://www.gold.ac.uk",
    "fields": [
        {
            "field": "university_name",
            "selector": "h1.page-title",
            "attr": "text",
            "postprocess": "strip"
        },
        {
            "field": "admission_url",
            "selector": "a[href*='admission']",
            "attr": "href",
            "postprocess": "absolute_url"
        }
    ]
}
```

Everything downstream:
✅ Selector testing
✅ Script generation
✅ Validation
✅ Batch scraping

Uses this spec.

---

# 🖥️ Streamlit Flow (User Experience)

## Page 1 — HTML Loader

```python
html_file = st.file_uploader("Upload HTML")
url = st.text_input("Or load from cached URL")

if st.button("Load"):
    html = load_html(html_file, url)
    st.session_state["html"] = html
```

Preview with:

```python
st.components.v1.html(html, height=400, scrolling=True)
```

---

## Page 2 — Schema Designer

Define fields dynamically:

```python
fields = st.data_editor(
    pd.DataFrame(columns=["field", "selector", "attr", "postprocess"]),
    num_rows="dynamic"
)
```

Store:

```python
st.session_state["spec"]["fields"] = fields.to_dict("records")
```

---

## Page 3 — Selector Tester

Live preview:

```python
from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser")

def test_selector(selector, attr):
    el = soup.select_one(selector)
    if not el:
        return None
    return el.get_text(strip=True) if attr == "text" else el.get(attr)
```

Display extracted values instantly.

---

## Page 4 — Code Generator

This is the magic 🪄

```python
def generate_parser(spec):
    lines = [
        "from bs4 import BeautifulSoup",
        "from urllib.parse import urljoin",
        "import json",
        "",
        "def parse(html, base_url=None):",
        "    soup = BeautifulSoup(html, 'html.parser')",
        "    data = {}",
        ""
    ]

    for f in spec["fields"]:
        lines += [
            f"    el = soup.select_one({repr(f['selector'])})",
            f"    value = None",
            f"    if el:",
            "        if " + repr(f["attr"]) + " == 'text':",
            "            value = el.get_text(strip=True)",
            "        else:",
            f"            value = el.get({repr(f['attr'])})",
        ]

        if f["postprocess"] == "absolute_url":
            lines += [
                "    if value and base_url:",
                "        value = urljoin(base_url, value)"
            ]

        lines += [f"    data[{repr(f['field'])}] = value", ""]

    lines += ["    return data"]

    return "\n".join(lines)
```

Display + download:

```python
code = generate_parser(spec)
st.code(code, language="python")
st.download_button("Download parser.py", code)
```

---

## Page 5 — Run Parser

Execute dynamically:

```python
namespace = {}
exec(code, namespace)

result = namespace["parse"](html, base_url=spec["base_url"])
st.json(result)
```

Save output to:

```
data/outputs/{spec_name}.json
```

---

# 🔥 Why this fits your existing ecosystem

This plugs directly into what you already built:

✔ Your HTML cache (`utils/storage.py`)
✔ JSON entity extraction dashboards
✔ Entity mapping workflows
✔ University scraping pipelines
✔ Streamlit multipage tools
✔ Research pipelines

You’re basically building a **scraping compiler**.

---

# 🚀 Optional Power Features (Next Level)

Given your background (ML + systems), these are natural extensions:

### ✅ Auto-suggest selectors using LLM

* User highlights text → model suggests CSS selector.

### ✅ Schema validation

* Enforce required fields, URL validation.

### ✅ Batch runner

* Run parser on 1,000 cached HTML files.

### ✅ Versioned parsers

```
parsers/
 └── university_v1.py
 └── university_v2.py
```

### ✅ Diff view

Compare JSON output between versions.

---

# 🧭 If you want

I can next:

✅ Generate a **full working Streamlit multipage project skeleton**
✅ Or help you refactor your existing code into this architecture
✅ Or add **auto selector discovery**
✅ Or integrate it with your current entity mapping tools

Just tell me which direction you want to push 👍

Excellent — let’s formalize this into a **clean, production-ready project structure** with **fully working code** for:

✅ FAST fetch (requests)
✅ Cloudflare detection
✅ Automatic Playwright fallback
✅ Streamlit UI
✅ Caching
✅ Logging
✅ Zero broken imports

This fits perfectly with your existing extractor tooling.

---

# 🗂️ Project Directory Structure

Create this structure under your repo (example: `tools/html_extractor/`):

```
html_extractor/
│
├── app.py
├── pages/
│   └── 00_1_Full_Course_Extractor_FAST.py
│
├── utils/
│   ├── __init__.py
│   ├── logger.py
│   ├── storage.py
│   ├── fast_fetch.py
│   ├── fetch_router_fast.py
│   ├── playwright_fetch.py
│   └── detect_block.py
│
├── data/
│   ├── html/
│   ├── json/
│   └── logs/
│
└── requirements.txt
```

---

---

# 📦 requirements.txt

```
streamlit
requests
beautifulsoup4
playwright
tqdm
```

After install:

```bash
pip install -r requirements.txt
playwright install
```

---

---

# 🧠 utils/logger.py

```python

```

---

---

# 💾 utils/storage.py

```python

```

---

---

# ⚡ utils/fast_fetch.py

```python

```

---

---

# 🧭 utils/fetch_router_fast.py

This extracts something meaningful (you can expand later).

```python

```

---

---

# 🛡️ utils/detect_block.py

```python

```

---

---

# 🎭 utils/playwright_fetch.py

```python

```

---

---

# 🖥️ pages/01_Full_Course_Extractor_FAST.py

```python

```

Run:

```bash
streamlit run app.py
```

---

---

# ✅ You Now Have

✔ Clean modular architecture
✔ Auto Cloudflare detection
✔ FAST + Browser fallback
✔ Persistent caching
✔ Streamlit UI
✔ Extensible extraction logic

This fits nicely with your broader scraping + ontology + entity pipeline you’re building.

---

---

# 🚀 Next Enhancements (Optional)

Given your pipeline scale, you may want next:

🔥 Bulk URL uploader
🔥 Retry + timeout control
🔥 Parallel crawling
🔥 Proxy support
🔥 Content quality scoring
🔥 Auto entity extraction
🔥 Graph linking
🔥 Dataset versioning
🔥 Streamlit multi-page dashboards

Just say what you want to build next 😄
```

## 📁 `app.py`

```python
import streamlit as st
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin
import json
import uuid

# =========================================================
# CONFIG
# =========================================================

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
HTML_DIR = DATA_DIR / "html"
PARSER_DIR = DATA_DIR / "parsers"
OUTPUT_DIR = DATA_DIR / "outputs"

for d in [HTML_DIR, PARSER_DIR, OUTPUT_DIR]:
    d.mkdir(parents=True, exist_ok=True)

st.set_page_config(page_title="🧩 HTML → JSON Parser Builder", layout="wide")
st.title("🧩 HTML → JSON Parser Builder")
st.caption("Generate Python extraction scripts from HTML interactively")

# =========================================================
# SESSION STATE
# =========================================================

if "html" not in st.session_state:
    st.session_state.html = ""

if "schema" not in st.session_state:
    st.session_state.schema = pd.DataFrame(
        columns=["field", "selector", "attr", "postprocess"]
    )

if "generated_code" not in st.session_state:
    st.session_state.generated_code = ""

# =========================================================
# UTILITIES
# =========================================================

def load_html_from_upload(uploaded):
    html = uploaded.read().decode("utf-8", errors="ignore")
    filename = f"{uuid.uuid4().hex}.html"
    path = HTML_DIR / filename
    path.write_text(html, encoding="utf-8")
    return html, path


def test_selector(html, selector, attr):
    if not html or not selector:
        return None

    soup = BeautifulSoup(html, "html.parser")
    el = soup.select_one(selector)
    if not el:
        return None

    if attr == "text":
        return el.get_text(strip=True)

    return el.get(attr)


def generate_parser_code(schema_df):
    lines = [
        "from bs4 import BeautifulSoup",
        "from urllib.parse import urljoin",
        "",
        "def parse(html: str, base_url: str = None) -> dict:",
        "    soup = BeautifulSoup(html, 'html.parser')",
        "    data = {}",
        "",
    ]

    for _, row in schema_df.iterrows():
        field = row["field"]
        selector = row["selector"]
        attr = row["attr"]
        post = row["postprocess"]

        if not field or not selector:
            continue

        lines += [
            f"    el = soup.select_one({repr(selector)})",
            "    value = None",
            "    if el:",
            f"        if {repr(attr)} == 'text':",
            "            value = el.get_text(strip=True)",
            "        else:",
            f"            value = el.get({repr(attr)})",
        ]

        if post == "absolute_url":
            lines += [
                "    if value and base_url:",
                "        value = urljoin(base_url, value)",
            ]

        if post == "lowercase":
            lines += [
                "    if isinstance(value, str):",
                "        value = value.lower()",
            ]

        lines += [
            f"    data[{repr(field)}] = value",
            "",
        ]

    lines += [
        "    return data",
        "",
    ]

    return "\n".join(lines)


def run_generated_parser(code, html):
    namespace = {}
    exec(code, namespace)
    return namespace["parse"](html)

# =========================================================
# LAYOUT
# =========================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["📥 Load HTML", "🧱 Define Schema", "🧪 Test Selectors", "⚙️ Generate Code", "📤 Run Parser"]
)

# =========================================================
# TAB 1 — LOAD HTML
# =========================================================

with tab1:
    st.subheader("📥 Load HTML")

    uploaded = st.file_uploader("Upload HTML file", type=["html", "htm"])
    raw_html = st.text_area("Or paste HTML manually", height=200)

    if st.button("Load HTML"):
        if uploaded:
            html, path = load_html_from_upload(uploaded)
            st.session_state.html = html
            st.success(f"Loaded HTML from {path.name}")

        elif raw_html.strip():
            st.session_state.html = raw_html
            st.success("Loaded HTML from text input")

        else:
            st.warning("Please upload or paste HTML")

    if st.session_state.html:
        st.info("HTML Preview")
        st.components.v1.html(
            st.session_state.html,
            height=350,
            scrolling=True,
        )

# =========================================================
# TAB 2 — SCHEMA DESIGNER
# =========================================================

with tab2:
    st.subheader("🧱 Define Extraction Schema")

    st.markdown("""
Define fields you want to extract:

- **field** → output JSON key  
- **selector** → CSS selector  
- **attr** → text / href / src / etc  
- **postprocess** → optional transformation  
""")

    st.session_state.schema = st.data_editor(
        st.session_state.schema,
        num_rows="dynamic",
        use_container_width=True,
        column_config={
            "attr": st.column_config.SelectboxColumn(
                "attr", options=["text", "href", "src"]
            ),
            "postprocess": st.column_config.SelectboxColumn(
                "postprocess", options=["", "absolute_url", "lowercase"]
            ),
        },
    )

# =========================================================
# TAB 3 — TEST SELECTORS
# =========================================================

with tab3:
    st.subheader("🧪 Test Selectors")

    if not st.session_state.html:
        st.warning("Load HTML first.")
    else:
        results = []

        for _, row in st.session_state.schema.iterrows():
            value = test_selector(
                st.session_state.html,
                row.get("selector"),
                row.get("attr"),
            )
            results.append({
                "field": row.get("field"),
                "selector": row.get("selector"),
                "value": value,
            })

        st.dataframe(pd.DataFrame(results), use_container_width=True)

# =========================================================
# TAB 4 — CODE GENERATOR
# =========================================================

with tab4:
    st.subheader("⚙️ Generate Python Parser")

    if st.button("Generate Code"):
        st.session_state.generated_code = generate_parser_code(
            st.session_state.schema
        )

    if st.session_state.generated_code:
        st.code(st.session_state.generated_code, language="python")

        parser_path = PARSER_DIR / "generated_parser.py"
        parser_path.write_text(st.session_state.generated_code, encoding="utf-8")

        st.download_button(
            "⬇️ Download parser.py",
            st.session_state.generated_code,
            file_name="parser.py",
        )

# =========================================================
# TAB 5 — RUN PARSER
# =========================================================

with tab5:
    st.subheader("📤 Run Generated Parser")

    if not st.session_state.generated_code:
        st.warning("Generate parser first.")
    elif not st.session_state.html:
        st.warning("Load HTML first.")
    else:
        if st.button("▶ Run Parser"):
            result = run_generated_parser(
                st.session_state.generated_code,
                st.session_state.html,
            )

            st.success("Extraction Successful")
            st.json(result)

            output_path = OUTPUT_DIR / "output.json"
            output_path.write_text(
                json.dumps(result, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )

            st.download_button(
                "⬇️ Download output.json",
                json.dumps(result, indent=2),
                file_name="output.json",
            )
```

## 📁 `links.txt`

```
https://www.studyinflanders.be/files/Vluhr_Bachelor_inlegblaadjes-sept2025.pdf
https://www.studyinflanders.be/programmes?search=&level%5B%5D=9730&level%5B%5D=10215
https://www.studyinflanders.be/files/Vluhr_Master_inlegblaadjes-sept2025.pdf

https://www.aalto.fi/en/study-options?language=en&degreeType=bachelors
```

## 📁 `pages/01_Full_Course_Extractor_FAST.py`

```python
import streamlit as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.logger import get_logger
from utils.storage import save_html
from utils.fast_fetch import fetch_html_fast
from utils.fetch_router_fast import extract_fast
from utils.detect_block import is_cloudflare_block
from utils.playwright_fetch import extract_playwright


st.set_page_config(layout="wide")
st.title("⚡ Smart Course Extractor")

url = st.text_input("Course URL")

if st.button("Extract") and url:
    progress = st.progress(0)
    status = st.empty()

    def step(p, msg):
        progress.progress(p)
        status.info(msg)

    logger = get_logger(url)

    # ---------------- FAST
    step(10, "Fetching HTML (FAST)")
    html = fetch_html_fast(url, logger)
    save_html(url, html)

    step(40, "Extracting (FAST)")
    data = extract_fast(url, logger)

    # ---------------- Detect block
    if is_cloudflare_block(html, data):
        st.warning("⚠️ Cloudflare detected — switching to browser mode")

        step(60, "Fetching via Playwright")
        data = extract_playwright(url, logger)
        data["_meta"]["fetch_mode"] = "PLAYWRIGHT"

    step(90, "Saving JSON")
    from utils.storage import save_json
    save_json(url, data)

    step(100, "Done ✅")

    st.success("Extraction completed")
    st.json(data)
```

## 📁 `pages/02_html_json_to_parser.py`

```python
import streamlit as st
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin
import json
import uuid
from datetime import datetime

# =========================================================
# PATH CONFIG
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

HTML_DIR = DATA_DIR / "html"
REGISTRY_DIR = DATA_DIR / "registry"
OUTPUT_DIR = DATA_DIR / "outputs"

REGISTRY_FILE = REGISTRY_DIR / "html_registry.json"

for d in [HTML_DIR, REGISTRY_DIR, OUTPUT_DIR]:
    d.mkdir(parents=True, exist_ok=True)

if not REGISTRY_FILE.exists():
    REGISTRY_FILE.write_text("[]", encoding="utf-8")

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🧠 HTML + JSON → Parser Generator",
    layout="wide"
)

st.title("🧠 HTML + JSON → Python Parser Generator")
st.caption("Store HTML, track provenance, infer selectors, generate parser code")

# =========================================================
# SESSION STATE
# =========================================================

if "html" not in st.session_state:
    st.session_state.html = ""

if "html_meta" not in st.session_state:
    st.session_state.html_meta = None

if "target_json" not in st.session_state:
    st.session_state.target_json = {}

if "schema" not in st.session_state:
    st.session_state.schema = pd.DataFrame(
        columns=["field", "selector", "attr", "confidence"]
    )

if "generated_code" not in st.session_state:
    st.session_state.generated_code = ""

# =========================================================
# REGISTRY UTILITIES
# =========================================================

def load_registry():
    return json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))


def save_registry(entries):
    REGISTRY_FILE.write_text(
        json.dumps(entries, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


def next_html_id(registry):
    if not registry:
        return "html_0001"
    last = sorted(registry, key=lambda x: x["id"])[-1]["id"]
    num = int(last.split("_")[1]) + 1
    return f"html_{num:04d}"


def store_html_with_registry(html: str, url: str | None):
    registry = load_registry()
    html_id = next_html_id(registry)

    filename = f"{html_id}.html"
    path = HTML_DIR / filename
    path.write_text(html, encoding="utf-8")

    entry = {
        "id": html_id,
        "url": url,
        "html_file": filename,
        "timestamp": datetime.utcnow().isoformat(),
        "size_kb": round(path.stat().st_size / 1024, 2)
    }

    registry.append(entry)
    save_registry(registry)

    return entry, path


# =========================================================
# CORE UTILITIES
# =========================================================

def load_json_from_upload(uploaded):
    raw = uploaded.read().decode("utf-8", errors="ignore")
    return json.loads(raw)


def build_css_selector(el):
    parts = []

    while el and el.name != "html":
        part = el.name

        if el.get("id"):
            part += f"#{el['id']}"
            parts.insert(0, part)
            break

        if el.get("class"):
            part += "." + ".".join(el.get("class"))

        siblings = el.find_previous_siblings(el.name)
        if siblings:
            part += f":nth-of-type({len(siblings)+1})"

        parts.insert(0, part)
        el = el.parent

    return " > ".join(parts)


def infer_schema_from_html_json(html: str, target_json: dict):
    soup = BeautifulSoup(html, "html.parser")
    rows = []

    for field, target_value in target_json.items():
        if not isinstance(target_value, (str, int, float)):
            continue

        target_value = str(target_value).strip()
        matches = []

        for el in soup.find_all(True):
            text = el.get_text(strip=True)

            if text == target_value:
                selector = build_css_selector(el)
                matches.append(("text", selector))

            for attr in ["href", "src", "content"]:
                if el.get(attr) == target_value:
                    selector = build_css_selector(el)
                    matches.append((attr, selector))

        if matches:
            attr, selector = sorted(matches, key=lambda x: len(x[1]))[0]
            confidence = "high"
        else:
            attr, selector = "", ""
            confidence = "missing"

        rows.append({
            "field": field,
            "selector": selector,
            "attr": attr,
            "confidence": confidence
        })

    return pd.DataFrame(rows)


def generate_parser_code(schema_df):
    lines = [
        "from bs4 import BeautifulSoup",
        "",
        "def parse(html: str) -> dict:",
        "    soup = BeautifulSoup(html, 'html.parser')",
        "    data = {}",
        "",
    ]

    for _, row in schema_df.iterrows():
        field = row["field"]
        selector = row["selector"]
        attr = row["attr"]

        if not field or not selector or not attr:
            continue

        lines += [
            f"    el = soup.select_one({repr(selector)})",
            "    value = None",
            "    if el:",
            f"        if {repr(attr)} == 'text':",
            "            value = el.get_text(strip=True)",
            "        else:",
            f"            value = el.get({repr(attr)})",
            f"    data[{repr(field)}] = value",
            "",
        ]

    lines += [
        "    return data",
        "",
    ]

    return "\n".join(lines)


def run_generated_parser(code, html):
    namespace = {}
    exec(code, namespace)
    return namespace["parse"](html)


# =========================================================
# UI TABS
# =========================================================

tab0, tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "📚 HTML Registry",
        "📥 Load HTML",
        "📥 Load JSON",
        "🤖 Auto Infer Schema",
        "⚙️ Generate Code",
        "▶ Run Parser"
    ]
)

# =========================================================
# TAB 0 — REGISTRY
# =========================================================

with tab0:
    st.subheader("📚 HTML Registry")

    registry = load_registry()

    if not registry:
        st.info("No HTML stored yet.")
    else:
        df = pd.DataFrame(registry)
        st.dataframe(df, use_container_width=True)

        selected = st.selectbox(
            "Select HTML",
            options=df["id"].tolist()
        )

        if st.button("📂 Load Selected HTML"):
            record = df[df["id"] == selected].iloc[0]
            html_path = HTML_DIR / record["html_file"]
            html = html_path.read_text(encoding="utf-8")

            st.session_state.html = html
            st.session_state.html_meta = record

            st.success(f"Loaded {record['id']}")

            st.components.v1.html(html, height=300, scrolling=True)

# =========================================================
# TAB 1 — LOAD HTML
# =========================================================

with tab1:
    st.subheader("📥 Load HTML")

    url_input = st.text_input("Source URL (optional)")
    uploaded = st.file_uploader("Upload HTML file", type=["html", "htm"])
    raw_html = st.text_area("Or paste HTML manually", height=200)

    if st.button("Store HTML"):
        if uploaded:
            html = uploaded.read().decode("utf-8", errors="ignore")
            entry, path = store_html_with_registry(html, url_input)
            st.session_state.html = html
            st.session_state.html_meta = entry
            st.success(f"Stored HTML as {entry['id']}")

        elif raw_html.strip():
            entry, path = store_html_with_registry(raw_html, url_input)
            st.session_state.html = raw_html
            st.session_state.html_meta = entry
            st.success(f"Stored HTML as {entry['id']}")

        else:
            st.warning("Please upload or paste HTML")

    if st.session_state.html:
        st.info("HTML Preview")
        st.components.v1.html(
            st.session_state.html,
            height=300,
            scrolling=True,
        )

# =========================================================
# TAB 2 — LOAD JSON
# =========================================================

with tab2:
    st.subheader("📥 Load Target JSON")

    uploaded_json = st.file_uploader("Upload JSON file", type=["json"])
    raw_json = st.text_area("Or paste JSON manually", height=200)

    if st.button("Load JSON"):
        try:
            if uploaded_json:
                st.session_state.target_json = load_json_from_upload(uploaded_json)
                st.success("Loaded JSON from file")

            elif raw_json.strip():
                st.session_state.target_json = json.loads(raw_json)
                st.success("Loaded JSON from text")

            else:
                st.warning("Please upload or paste JSON")

        except Exception as e:
            st.error(f"Invalid JSON: {e}")

    if st.session_state.target_json:
        st.json(st.session_state.target_json)

# =========================================================
# TAB 3 — AUTO INFER
# =========================================================

with tab3:
    st.subheader("🤖 Auto Infer Extraction Schema")

    if not st.session_state.html:
        st.warning("Load HTML first.")
    elif not st.session_state.target_json:
        st.warning("Load target JSON first.")
    else:
        if st.button("✨ Infer Schema Automatically"):
            schema = infer_schema_from_html_json(
                st.session_state.html,
                st.session_state.target_json
            )
            st.session_state.schema = schema
            st.success("Schema inferred!")

        st.dataframe(st.session_state.schema, use_container_width=True)

# =========================================================
# TAB 4 — GENERATE CODE
# =========================================================

with tab4:
    st.subheader("⚙️ Generate Python Parser")

    if st.session_state.schema.empty:
        st.warning("No schema available.")
    else:
        if st.button("Generate Parser Code"):
            st.session_state.generated_code = generate_parser_code(
                st.session_state.schema
            )

        if st.session_state.generated_code:
            st.code(st.session_state.generated_code, language="python")

            st.download_button(
                "⬇️ Download parser.py",
                st.session_state.generated_code,
                file_name="parser.py",
            )

# =========================================================
# TAB 5 — RUN PARSER
# =========================================================

with tab5:
    st.subheader("▶ Run Generated Parser")

    if not st.session_state.generated_code:
        st.warning("Generate parser code first.")
    elif not st.session_state.html:
        st.warning("Load HTML first.")
    else:
        if st.button("Run Parser"):
            result = run_generated_parser(
                st.session_state.generated_code,
                st.session_state.html,
            )

            st.success("Extraction Successful")
            st.json(result)

            output_path = OUTPUT_DIR / "output.json"
            output_path.write_text(
                json.dumps(result, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )

            st.download_button(
                "⬇️ Download output.json",
                json.dumps(result, indent=2),
                file_name="output.json",
            )


# import streamlit as st
# import pandas as pd
# from bs4 import BeautifulSoup
# from pathlib import Path
# from urllib.parse import urljoin
# import json
# import uuid

# # =========================================================
# # CONFIG
# # =========================================================

# BASE_DIR = Path(__file__).parent
# DATA_DIR = BASE_DIR / "data"
# HTML_DIR = DATA_DIR / "html"
# OUTPUT_DIR = DATA_DIR / "outputs"

# for d in [HTML_DIR, OUTPUT_DIR]:
#     d.mkdir(parents=True, exist_ok=True)

# st.set_page_config(page_title="🧠 HTML + JSON → Python Parser Generator", layout="wide")
# st.title("🧠 HTML + JSON → Python Parser Generator")
# st.caption("Automatically generate Python extraction code from HTML and target JSON")

# # =========================================================
# # SESSION STATE
# # =========================================================

# if "html" not in st.session_state:
#     st.session_state.html = ""

# if "target_json" not in st.session_state:
#     st.session_state.target_json = {}

# if "schema" not in st.session_state:
#     st.session_state.schema = pd.DataFrame(
#         columns=["field", "selector", "attr", "confidence"]
#     )

# if "generated_code" not in st.session_state:
#     st.session_state.generated_code = ""

# # =========================================================
# # UTILITIES
# # =========================================================

# def load_html_from_upload(uploaded):
#     html = uploaded.read().decode("utf-8", errors="ignore")
#     filename = f"{uuid.uuid4().hex}.html"
#     path = HTML_DIR / filename
#     path.write_text(html, encoding="utf-8")
#     return html, path


# def load_json_from_upload(uploaded):
#     raw = uploaded.read().decode("utf-8", errors="ignore")
#     return json.loads(raw)


# def build_css_selector(el):
#     """
#     Generate stable CSS selector for an element.
#     """
#     parts = []

#     while el and el.name != "html":
#         part = el.name

#         if el.get("id"):
#             part += f"#{el['id']}"
#             parts.insert(0, part)
#             break

#         if el.get("class"):
#             part += "." + ".".join(el.get("class"))

#         siblings = el.find_previous_siblings(el.name)
#         if siblings:
#             part += f":nth-of-type({len(siblings)+1})"

#         parts.insert(0, part)
#         el = el.parent

#     return " > ".join(parts)


# def infer_schema_from_html_json(html: str, target_json: dict):
#     """
#     Attempt to infer CSS selectors for each JSON field automatically.
#     """
#     soup = BeautifulSoup(html, "html.parser")
#     rows = []

#     for field, target_value in target_json.items():
#         if not isinstance(target_value, (str, int, float)):
#             continue

#         target_value = str(target_value).strip()
#         matches = []

#         for el in soup.find_all(True):
#             text = el.get_text(strip=True)

#             # text match
#             if text == target_value:
#                 selector = build_css_selector(el)
#                 matches.append(("text", selector))

#             # attribute match
#             for attr in ["href", "src", "content"]:
#                 if el.get(attr) == target_value:
#                     selector = build_css_selector(el)
#                     matches.append((attr, selector))

#         if matches:
#             attr, selector = sorted(matches, key=lambda x: len(x[1]))[0]
#             confidence = "high"
#         else:
#             attr, selector = "", ""
#             confidence = "missing"

#         rows.append({
#             "field": field,
#             "selector": selector,
#             "attr": attr,
#             "confidence": confidence
#         })

#     return pd.DataFrame(rows)


# def generate_parser_code(schema_df):
#     lines = [
#         "from bs4 import BeautifulSoup",
#         "from urllib.parse import urljoin",
#         "",
#         "def parse(html: str, base_url: str = None) -> dict:",
#         "    soup = BeautifulSoup(html, 'html.parser')",
#         "    data = {}",
#         "",
#     ]

#     for _, row in schema_df.iterrows():
#         field = row["field"]
#         selector = row["selector"]
#         attr = row["attr"]

#         if not field or not selector or not attr:
#             continue

#         lines += [
#             f"    el = soup.select_one({repr(selector)})",
#             "    value = None",
#             "    if el:",
#             f"        if {repr(attr)} == 'text':",
#             "            value = el.get_text(strip=True)",
#             "        else:",
#             f"            value = el.get({repr(attr)})",
#             f"    data[{repr(field)}] = value",
#             "",
#         ]

#     lines += [
#         "    return data",
#         "",
#     ]

#     return "\n".join(lines)


# def run_generated_parser(code, html):
#     namespace = {}
#     exec(code, namespace)
#     return namespace["parse"](html)


# # =========================================================
# # UI TABS
# # =========================================================

# tab1, tab2, tab3, tab4, tab5 = st.tabs(
#     [
#         "📥 Load HTML",
#         "📥 Load JSON",
#         "🤖 Auto Infer Schema",
#         "⚙️ Generate Code",
#         "▶ Run Parser"
#     ]
# )

# # =========================================================
# # TAB 1 — LOAD HTML
# # =========================================================

# with tab1:
#     st.subheader("📥 Load HTML")

#     uploaded = st.file_uploader("Upload HTML file", type=["html", "htm"])
#     raw_html = st.text_area("Or paste HTML manually", height=200)

#     if st.button("Load HTML"):
#         if uploaded:
#             html, path = load_html_from_upload(uploaded)
#             st.session_state.html = html
#             st.success(f"Loaded HTML from {path.name}")

#         elif raw_html.strip():
#             st.session_state.html = raw_html
#             st.success("Loaded HTML from text input")

#         else:
#             st.warning("Please upload or paste HTML")

#     if st.session_state.html:
#         st.info("HTML Preview")
#         st.components.v1.html(
#             st.session_state.html,
#             height=300,
#             scrolling=True,
#         )

# # =========================================================
# # TAB 2 — LOAD JSON
# # =========================================================

# with tab2:
#     st.subheader("📥 Load Target JSON")

#     uploaded_json = st.file_uploader("Upload JSON file", type=["json"])
#     raw_json = st.text_area("Or paste JSON manually", height=200)

#     if st.button("Load JSON"):
#         if uploaded_json:
#             st.session_state.target_json = load_json_from_upload(uploaded_json)
#             st.success("Loaded JSON from file")

#         elif raw_json.strip():
#             st.session_state.target_json = json.loads(raw_json)
#             st.success("Loaded JSON from text")

#         else:
#             st.warning("Please upload or paste JSON")

#     if st.session_state.target_json:
#         st.json(st.session_state.target_json)

# # =========================================================
# # TAB 3 — AUTO INFER
# # =========================================================

# with tab3:
#     st.subheader("🤖 Auto Infer Extraction Schema")

#     if not st.session_state.html:
#         st.warning("Load HTML first.")
#     elif not st.session_state.target_json:
#         st.warning("Load target JSON first.")
#     else:
#         if st.button("✨ Infer Schema Automatically"):
#             schema = infer_schema_from_html_json(
#                 st.session_state.html,
#                 st.session_state.target_json
#             )
#             st.session_state.schema = schema
#             st.success("Schema inferred!")

#         st.dataframe(st.session_state.schema, use_container_width=True)

# # =========================================================
# # TAB 4 — GENERATE CODE
# # =========================================================

# with tab4:
#     st.subheader("⚙️ Generate Python Parser")

#     if st.session_state.schema.empty:
#         st.warning("No schema available.")
#     else:
#         if st.button("Generate Parser Code"):
#             st.session_state.generated_code = generate_parser_code(
#                 st.session_state.schema
#             )

#         if st.session_state.generated_code:
#             st.code(st.session_state.generated_code, language="python")

#             st.download_button(
#                 "⬇️ Download parser.py",
#                 st.session_state.generated_code,
#                 file_name="parser.py",
#             )

# # =========================================================
# # TAB 5 — RUN PARSER
# # =========================================================

# with tab5:
#     st.subheader("▶ Run Generated Parser")

#     if not st.session_state.generated_code:
#         st.warning("Generate parser code first.")
#     elif not st.session_state.html:
#         st.warning("Load HTML first.")
#     else:
#         if st.button("Run Parser"):
#             result = run_generated_parser(
#                 st.session_state.generated_code,
#                 st.session_state.html,
#             )

#             st.success("Extraction Successful")
#             st.json(result)

#             output_path = OUTPUT_DIR / "output.json"
#             output_path.write_text(
#                 json.dumps(result, indent=2, ensure_ascii=False),
#                 encoding="utf-8",
#             )

#             st.download_button(
#                 "⬇️ Download output.json",
#                 json.dumps(result, indent=2),
#                 file_name="output.json",
#             )
```

## 📁 `pages/03_csv_to_scholarship_json.py`

```python
import streamlit as st
import pandas as pd
from pathlib import Path
import json
from io import StringIO
from datetime import datetime

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🎓 CSV → Scholarship JSON Converter",
    layout="wide"
)

st.title("🎓 CSV → Scholarship JSON Converter")
st.caption("Paste or upload CSV, repair malformed rows, store it, and convert to structured JSON")

# =========================================================
# PATHS
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

INPUT_DIR = DATA_DIR / "inputs"
OUTPUT_DIR = DATA_DIR / "outputs"

for d in [INPUT_DIR, OUTPUT_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# =========================================================
# SESSION STATE
# =========================================================

if "csv_text" not in st.session_state:
    st.session_state.csv_text = ""

if "df" not in st.session_state:
    st.session_state.df = None

# =========================================================
# CSV REPAIR ENGINE
# =========================================================

def robust_parse_csv(text: str, expected_cols=7):
    """
    Repairs malformed CSV rows where commas appear inside fields.
    """
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    header = lines[0].split(",")

    rows = []
    broken_rows = []

    for idx, line in enumerate(lines[1:], start=2):
        parts = [p.strip() for p in line.split(",")]

        # Too many columns → merge overflow into last column
        if len(parts) > expected_cols:
            fixed = parts[:expected_cols-1]
            overflow = parts[expected_cols-1:]
            fixed.append(", ".join(overflow))
            parts = fixed
            broken_rows.append(idx)

        # Too few columns → pad
        if len(parts) < expected_cols:
            parts += [""] * (expected_cols - len(parts))
            broken_rows.append(idx)

        rows.append(parts)

    df = pd.DataFrame(rows, columns=header)
    return df, broken_rows


# =========================================================
# DATA NORMALIZATION
# =========================================================

def normalize_list(text: str):
    if not isinstance(text, str):
        return []
    text = text.replace("|", ",")
    return [p.strip() for p in text.split(",") if p.strip()]


def parse_universities(text: str):
    results = []
    if not isinstance(text, str):
        return results

    entries = text.split(",")

    for entry in entries:
        entry = entry.strip()
        if ":" in entry:
            uni, programs = entry.split(":", 1)
            programs = normalize_list(programs)
        else:
            uni = entry
            programs = []

        results.append({
            "university": uni.strip(),
            "programs": programs
        })

    return results


def row_to_json(row, idx):
    return {
        "id": f"sch_{idx:04d}",
        "name": str(row.get("name", "")).strip(),
        "country": str(row.get("country", "")).strip(),
        "description": str(row.get("description", "")).strip(),
        "eligibility": normalize_list(row.get("eligibility")),
        "type": str(row.get("type", "")).strip(),
        "universities": parse_universities(row.get("universities")),
        "link": str(row.get("link", "")).strip(),
        "tags": normalize_list(row.get("eligibility")) + normalize_list(row.get("type")),
    }


def dataframe_to_json(df: pd.DataFrame):
    records = []
    for i, row in df.iterrows():
        records.append(row_to_json(row, i + 1))
    return records


# =========================================================
# CSV STORAGE
# =========================================================

def next_csv_filename():
    existing = sorted(INPUT_DIR.glob("csv_*.csv"))
    if not existing:
        return "csv_0001.csv"
    last = existing[-1].stem.split("_")[1]
    return f"csv_{int(last)+1:04d}.csv"


def save_csv_text(text: str):
    filename = next_csv_filename()
    path = INPUT_DIR / filename
    path.write_text(text, encoding="utf-8")
    return path


# =========================================================
# UI
# =========================================================

st.subheader("📥 Input CSV")

tab_upload, tab_text = st.tabs(["Upload CSV File", "Paste CSV Text"])

# ---------------------------
# Upload CSV
# ---------------------------

with tab_upload:
    uploaded = st.file_uploader("Upload CSV", type=["csv"])

    if uploaded:
        st.session_state.csv_text = uploaded.read().decode("utf-8", errors="ignore")
        st.success("CSV loaded from file")


# ---------------------------
# Paste CSV
# ---------------------------

with tab_text:
    csv_text = st.text_area(
        "Paste CSV content here",
        value=st.session_state.csv_text,
        height=280
    )

    if st.button("📋 Load CSV from Text"):
        if csv_text.strip():
            st.session_state.csv_text = csv_text
            st.success("CSV loaded from text")
        else:
            st.warning("Paste CSV text first")


# =========================================================
# Parse + Save
# =========================================================

if st.session_state.csv_text:

    try:
        df, broken_rows = robust_parse_csv(st.session_state.csv_text)
        st.session_state.df = df

        st.subheader("📄 Parsed CSV Preview")
        st.dataframe(df, use_container_width=True)

        if broken_rows:
            st.warning(f"⚠️ Repaired malformed rows: {broken_rows}")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("💾 Save CSV to Dataset"):
                path = save_csv_text(st.session_state.csv_text)
                st.success(f"Saved CSV → {path.name}")

        with col2:
            st.info(f"Rows: {len(df)} | Columns: {len(df.columns)}")

    except Exception as e:
        st.error(f"Failed to parse CSV: {e}")
        st.stop()

# =========================================================
# Convert to JSON
# =========================================================

if st.session_state.df is not None:

    REQUIRED_COLUMNS = [
        "name",
        "country",
        "description",
        "eligibility",
        "type",
        "universities",
        "link"
    ]

    missing = [c for c in REQUIRED_COLUMNS if c not in st.session_state.df.columns]

    if missing:
        st.error(f"Missing required columns: {missing}")
        st.stop()

    if st.button("🔄 Convert to JSON"):
        json_data = dataframe_to_json(st.session_state.df)

        st.subheader("✅ Generated JSON Preview (first 5)")
        st.json(json_data[:5])

        output_path = OUTPUT_DIR / "scholarships.json"
        output_path.write_text(
            json.dumps(json_data, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )

        st.success(f"Saved JSON → {output_path}")

        st.download_button(
            "⬇️ Download scholarships.json",
            json.dumps(json_data, indent=2, ensure_ascii=False),
            file_name="scholarships.json",
            mime="application/json"
        )


# import streamlit as st
# import pandas as pd
# from pathlib import Path
# import json
# from io import StringIO
# from datetime import datetime

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="🎓 CSV → Scholarship JSON Converter",
#     layout="wide"
# )

# st.title("🎓 CSV → Scholarship JSON Converter")
# st.caption("Paste or upload CSV, store it, and convert to structured JSON")

# # =========================================================
# # PATHS
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parents[1]
# DATA_DIR = BASE_DIR / "data"

# INPUT_DIR = DATA_DIR / "inputs"
# OUTPUT_DIR = DATA_DIR / "outputs"

# for d in [INPUT_DIR, OUTPUT_DIR]:
#     d.mkdir(parents=True, exist_ok=True)

# # =========================================================
# # SESSION STATE
# # =========================================================

# if "csv_text" not in st.session_state:
#     st.session_state.csv_text = ""

# if "df" not in st.session_state:
#     st.session_state.df = None

# # =========================================================
# # HELPERS
# # =========================================================

# def next_csv_filename():
#     existing = sorted(INPUT_DIR.glob("csv_*.csv"))
#     if not existing:
#         return "csv_0001.csv"
#     last = existing[-1].stem.split("_")[1]
#     return f"csv_{int(last)+1:04d}.csv"


# def save_csv_text(text: str):
#     filename = next_csv_filename()
#     path = INPUT_DIR / filename
#     path.write_text(text, encoding="utf-8")
#     return path


# def normalize_list(text: str):
#     if not isinstance(text, str):
#         return []
#     text = text.replace("|", ",")
#     return [p.strip() for p in text.split(",") if p.strip()]


# def parse_universities(text: str):
#     results = []
#     if not isinstance(text, str):
#         return results

#     entries = text.split(",")

#     for entry in entries:
#         entry = entry.strip()
#         if ":" in entry:
#             uni, programs = entry.split(":", 1)
#             programs = normalize_list(programs)
#         else:
#             uni = entry
#             programs = []

#         results.append({
#             "university": uni.strip(),
#             "programs": programs
#         })

#     return results


# def row_to_json(row, idx):
#     return {
#         "id": f"sch_{idx:04d}",
#         "name": str(row.get("name", "")).strip(),
#         "country": str(row.get("country", "")).strip(),
#         "description": str(row.get("description", "")).strip(),
#         "eligibility": normalize_list(row.get("eligibility")),
#         "type": str(row.get("type", "")).strip(),
#         "universities": parse_universities(row.get("universities")),
#         "link": str(row.get("link", "")).strip(),
#         "tags": normalize_list(row.get("eligibility")) + normalize_list(row.get("type")),
#     }


# def dataframe_to_json(df: pd.DataFrame):
#     records = []
#     for i, row in df.iterrows():
#         records.append(row_to_json(row, i + 1))
#     return records


# # =========================================================
# # UI
# # =========================================================

# st.subheader("📥 Input CSV")

# tab_upload, tab_text = st.tabs(["Upload CSV File", "Paste CSV Text"])

# # ---------------------------
# # Upload CSV
# # ---------------------------

# with tab_upload:
#     uploaded = st.file_uploader("Upload CSV", type=["csv"])

#     if uploaded:
#         st.session_state.csv_text = uploaded.read().decode("utf-8", errors="ignore")
#         st.success("CSV loaded from file")


# # ---------------------------
# # Paste CSV
# # ---------------------------

# with tab_text:
#     csv_text = st.text_area(
#         "Paste CSV content here",
#         value=st.session_state.csv_text,
#         height=250
#     )

#     if st.button("📋 Load CSV from Text"):
#         if csv_text.strip():
#             st.session_state.csv_text = csv_text
#             st.success("CSV loaded from text")
#         else:
#             st.warning("Paste CSV text first")


# # =========================================================
# # Parse + Save
# # =========================================================

# if st.session_state.csv_text:

#     try:
#         df = pd.read_csv(StringIO(st.session_state.csv_text))
#         st.session_state.df = df

#         st.subheader("📄 Parsed CSV Preview")
#         st.dataframe(df, use_container_width=True)

#         if st.button("💾 Save CSV to Dataset"):
#             path = save_csv_text(st.session_state.csv_text)
#             st.success(f"Saved CSV → {path.name}")

#     except Exception as e:
#         st.error(f"Failed to parse CSV: {e}")
#         st.stop()

# # =========================================================
# # Convert to JSON
# # =========================================================

# if st.session_state.df is not None:

#     REQUIRED_COLUMNS = [
#         "name",
#         "country",
#         "description",
#         "eligibility",
#         "type",
#         "universities",
#         "link"
#     ]

#     missing = [c for c in REQUIRED_COLUMNS if c not in st.session_state.df.columns]

#     if missing:
#         st.error(f"Missing required columns: {missing}")
#         st.stop()

#     if st.button("🔄 Convert to JSON"):
#         json_data = dataframe_to_json(st.session_state.df)

#         st.subheader("✅ Generated JSON Preview (first 5)")
#         st.json(json_data[:5])

#         output_path = OUTPUT_DIR / "scholarships.json"
#         output_path.write_text(
#             json.dumps(json_data, indent=2, ensure_ascii=False),
#             encoding="utf-8"
#         )

#         st.success(f"Saved JSON → {output_path}")

#         st.download_button(
#             "⬇️ Download scholarships.json",
#             json.dumps(json_data, indent=2, ensure_ascii=False),
#             file_name="scholarships.json",
#             mime="application/json"
#         )
```

## 📁 `pages/04_html_json_parser_builder.py`

```python
import streamlit as st
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
import json
from datetime import datetime

# =========================================================
# PATH CONFIG
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

HTML_DIR = DATA_DIR / "html"
REGISTRY_DIR = DATA_DIR / "registry"
OUTPUT_DIR = DATA_DIR / "outputs"

REGISTRY_FILE = REGISTRY_DIR / "html_registry.json"

for d in [HTML_DIR, REGISTRY_DIR, OUTPUT_DIR]:
    d.mkdir(parents=True, exist_ok=True)

if not REGISTRY_FILE.exists():
    REGISTRY_FILE.write_text("[]", encoding="utf-8")

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🧠 HTML + JSON → Parser Generator",
    layout="wide"
)

st.title("🧠 HTML + JSON → Python Parser Generator")
st.caption("Load HTML + JSON → Infer selectors → Generate reusable Python parser")

# =========================================================
# SESSION STATE
# =========================================================

if "html" not in st.session_state:
    st.session_state.html = ""

if "html_meta" not in st.session_state:
    st.session_state.html_meta = None

if "target_json" not in st.session_state:
    st.session_state.target_json = {}

if "schema" not in st.session_state:
    st.session_state.schema = pd.DataFrame(
        columns=["field", "selector", "attr", "confidence"]
    )

if "generated_code" not in st.session_state:
    st.session_state.generated_code = ""

# =========================================================
# REGISTRY UTILITIES
# =========================================================

def load_registry():
    return json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))


def save_registry(entries):
    REGISTRY_FILE.write_text(
        json.dumps(entries, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


def next_html_id(registry):
    if not registry:
        return "html_0001"
    last = sorted(registry, key=lambda x: x["id"])[-1]["id"]
    num = int(last.split("_")[1]) + 1
    return f"html_{num:04d}"


def store_html_with_registry(html: str, url: str | None):
    registry = load_registry()
    html_id = next_html_id(registry)

    filename = f"{html_id}.html"
    path = HTML_DIR / filename
    path.write_text(html, encoding="utf-8")

    entry = {
        "id": html_id,
        "url": url,
        "html_file": filename,
        "timestamp": datetime.utcnow().isoformat(),
        "size_kb": round(path.stat().st_size / 1024, 2)
    }

    registry.append(entry)
    save_registry(registry)

    return entry, path

# =========================================================
# CORE UTILITIES
# =========================================================

def build_css_selector(el):
    parts = []
    while el and el.name != "html":
        part = el.name

        if el.get("id"):
            part += f"#{el['id']}"
            parts.insert(0, part)
            break

        if el.get("class"):
            part += "." + ".".join(el.get("class"))

        siblings = el.find_previous_siblings(el.name)
        if siblings:
            part += f":nth-of-type({len(siblings)+1})"

        parts.insert(0, part)
        el = el.parent

    return " > ".join(parts)


def normalize_target_json(target_json):
    """
    Supports:
      - dict
      - list[dict]
    """
    if isinstance(target_json, list):
        if not target_json:
            return None
        return target_json[0]

    if isinstance(target_json, dict):
        return target_json

    return None


def infer_schema_from_html_json(html: str, target_json):
    target_json = normalize_target_json(target_json)

    if not isinstance(target_json, dict):
        st.error("Target JSON must be an object or list of objects.")
        return pd.DataFrame()

    soup = BeautifulSoup(html, "html.parser")
    rows = []

    for field, target_value in target_json.items():
        if not isinstance(target_value, (str, int, float)):
            continue

        target_value = str(target_value).strip()
        matches = []

        for el in soup.find_all(True):
            text = el.get_text(strip=True)

            if text == target_value:
                selector = build_css_selector(el)
                matches.append(("text", selector))

            for attr in ["href", "src", "content"]:
                if el.get(attr) == target_value:
                    selector = build_css_selector(el)
                    matches.append((attr, selector))

        if matches:
            attr, selector = sorted(matches, key=lambda x: len(x[1]))[0]
            confidence = "high"
        else:
            attr, selector = "", ""
            confidence = "missing"

        rows.append({
            "field": field,
            "selector": selector,
            "attr": attr,
            "confidence": confidence
        })

    return pd.DataFrame(rows)


def generate_parser_code(schema_df):
    lines = [
        "from bs4 import BeautifulSoup",
        "",
        "def parse(html: str) -> dict:",
        "    soup = BeautifulSoup(html, 'html.parser')",
        "    data = {}",
        "",
    ]

    for _, row in schema_df.iterrows():
        field = row["field"]
        selector = row["selector"]
        attr = row["attr"]

        if not field or not selector or not attr:
            continue

        lines += [
            f"    el = soup.select_one({repr(selector)})",
            "    value = None",
            "    if el:",
            f"        if {repr(attr)} == 'text':",
            "            value = el.get_text(strip=True)",
            "        else:",
            f"            value = el.get({repr(attr)})",
            f"    data[{repr(field)}] = value",
            "",
        ]

    lines += ["    return data", ""]
    return "\n".join(lines)


def run_generated_parser(code, html):
    namespace = {}
    exec(code, namespace)
    return namespace["parse"](html)

# =========================================================
# ===================== UI LAYOUT =========================
# =========================================================

col_left, col_right = st.columns([1.1, 1])

# =========================================================
# LEFT PANEL — INPUTS
# =========================================================

with col_left:
    st.subheader("📥 HTML Source")

    registry = load_registry()
    if registry:
        df_reg = pd.DataFrame(registry)
        selected = st.selectbox(
            "Load existing HTML",
            [""] + df_reg["id"].tolist()
        )

        if selected:
            record = df_reg[df_reg["id"] == selected].iloc[0]
            html_path = HTML_DIR / record["html_file"]
            st.session_state.html = html_path.read_text(encoding="utf-8")
            st.session_state.html_meta = record
            st.success(f"Loaded {record['id']}")

    url_input = st.text_input("Source URL (optional)")
    uploaded_html = st.file_uploader("Upload HTML", type=["html", "htm"])
    raw_html = st.text_area("Or paste HTML", height=160)

    if st.button("💾 Store HTML"):
        if uploaded_html:
            html = uploaded_html.read().decode("utf-8", errors="ignore")
            entry, _ = store_html_with_registry(html, url_input)
            st.session_state.html = html
            st.session_state.html_meta = entry
            st.success(f"Stored as {entry['id']}")

        elif raw_html.strip():
            entry, _ = store_html_with_registry(raw_html, url_input)
            st.session_state.html = raw_html
            st.session_state.html_meta = entry
            st.success(f"Stored as {entry['id']}")

        else:
            st.warning("Provide HTML input.")

    if st.session_state.html:
        with st.expander("🔍 HTML Preview", expanded=False):
            st.components.v1.html(st.session_state.html, height=250, scrolling=True)

    st.divider()
    st.subheader("📥 Target JSON")

    uploaded_json = st.file_uploader("Upload JSON", type=["json"])
    raw_json = st.text_area("Or paste JSON", height=160)

    if st.button("📂 Load JSON"):
        try:
            if uploaded_json:
                st.session_state.target_json = json.loads(
                    uploaded_json.read().decode("utf-8")
                )
            elif raw_json.strip():
                st.session_state.target_json = json.loads(raw_json)
            else:
                st.warning("Provide JSON input.")
                st.stop()

            if isinstance(st.session_state.target_json, list):
                st.info(
                    f"Loaded JSON list with {len(st.session_state.target_json)} records. "
                    f"Using first record for schema inference."
                )

            st.success("JSON Loaded")

        except Exception as e:
            st.error(f"Invalid JSON: {e}")

    if st.session_state.target_json:
        with st.expander("🧾 JSON Preview", expanded=False):
            st.json(st.session_state.target_json)

# =========================================================
# RIGHT PANEL — PIPELINE
# =========================================================

with col_right:
    st.subheader("🤖 Schema Inference")

    if st.button("✨ Infer Schema"):
        if not st.session_state.html:
            st.warning("HTML not loaded.")
        elif not st.session_state.target_json:
            st.warning("JSON not loaded.")
        else:
            st.session_state.schema = infer_schema_from_html_json(
                st.session_state.html,
                st.session_state.target_json
            )
            st.success("Schema inferred")

    st.data_editor(
        st.session_state.schema,
        use_container_width=True,
        num_rows="dynamic"
    )

    st.divider()
    st.subheader("⚙️ Python Parser")

    if st.button("🧬 Generate Parser"):
        if st.session_state.schema.empty:
            st.warning("Schema is empty.")
        else:
            st.session_state.generated_code = generate_parser_code(
                st.session_state.schema
            )

    if st.session_state.generated_code:
        st.code(st.session_state.generated_code, language="python")

        st.download_button(
            "⬇️ Download parser.py",
            st.session_state.generated_code,
            file_name="parser.py"
        )

    st.divider()
    st.subheader("▶ Execute Parser")

    if st.button("▶ Run Parser"):
        if not st.session_state.generated_code:
            st.warning("Generate parser first.")
        else:
            result = run_generated_parser(
                st.session_state.generated_code,
                st.session_state.html
            )

            st.success("Extraction Successful")
            st.json(result)

            output_path = OUTPUT_DIR / "output.json"
            output_path.write_text(
                json.dumps(result, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )

            st.download_button(
                "⬇️ Download output.json",
                json.dumps(result, indent=2),
                file_name="output.json",
            )


# import streamlit as st
# import pandas as pd
# from bs4 import BeautifulSoup
# from pathlib import Path
# from urllib.parse import urljoin
# import json
# from datetime import datetime

# # =========================================================
# # PATH CONFIG
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parents[1]
# DATA_DIR = BASE_DIR / "data"

# HTML_DIR = DATA_DIR / "html"
# REGISTRY_DIR = DATA_DIR / "registry"
# OUTPUT_DIR = DATA_DIR / "outputs"

# REGISTRY_FILE = REGISTRY_DIR / "html_registry.json"

# for d in [HTML_DIR, REGISTRY_DIR, OUTPUT_DIR]:
#     d.mkdir(parents=True, exist_ok=True)

# if not REGISTRY_FILE.exists():
#     REGISTRY_FILE.write_text("[]", encoding="utf-8")

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="🧠 HTML + JSON → Parser Generator",
#     layout="wide"
# )

# st.title("🧠 HTML + JSON → Python Parser Generator")
# st.caption("Load HTML + JSON → Infer selectors → Generate reusable Python parser")

# # =========================================================
# # SESSION STATE
# # =========================================================

# if "html" not in st.session_state:
#     st.session_state.html = ""

# if "html_meta" not in st.session_state:
#     st.session_state.html_meta = None

# if "target_json" not in st.session_state:
#     st.session_state.target_json = {}

# if "schema" not in st.session_state:
#     st.session_state.schema = pd.DataFrame(
#         columns=["field", "selector", "attr", "confidence"]
#     )

# if "generated_code" not in st.session_state:
#     st.session_state.generated_code = ""

# # =========================================================
# # REGISTRY UTILITIES
# # =========================================================

# def load_registry():
#     return json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))


# def save_registry(entries):
#     REGISTRY_FILE.write_text(
#         json.dumps(entries, indent=2, ensure_ascii=False),
#         encoding="utf-8"
#     )


# def next_html_id(registry):
#     if not registry:
#         return "html_0001"
#     last = sorted(registry, key=lambda x: x["id"])[-1]["id"]
#     num = int(last.split("_")[1]) + 1
#     return f"html_{num:04d}"


# def store_html_with_registry(html: str, url: str | None):
#     registry = load_registry()
#     html_id = next_html_id(registry)

#     filename = f"{html_id}.html"
#     path = HTML_DIR / filename
#     path.write_text(html, encoding="utf-8")

#     entry = {
#         "id": html_id,
#         "url": url,
#         "html_file": filename,
#         "timestamp": datetime.utcnow().isoformat(),
#         "size_kb": round(path.stat().st_size / 1024, 2)
#     }

#     registry.append(entry)
#     save_registry(registry)

#     return entry, path


# # =========================================================
# # CORE UTILITIES
# # =========================================================

# def build_css_selector(el):
#     parts = []
#     while el and el.name != "html":
#         part = el.name

#         if el.get("id"):
#             part += f"#{el['id']}"
#             parts.insert(0, part)
#             break

#         if el.get("class"):
#             part += "." + ".".join(el.get("class"))

#         siblings = el.find_previous_siblings(el.name)
#         if siblings:
#             part += f":nth-of-type({len(siblings)+1})"

#         parts.insert(0, part)
#         el = el.parent

#     return " > ".join(parts)


# def infer_schema_from_html_json(html: str, target_json: dict):
#     soup = BeautifulSoup(html, "html.parser")
#     rows = []

#     for field, target_value in target_json.items():
#         if not isinstance(target_value, (str, int, float)):
#             continue

#         target_value = str(target_value).strip()
#         matches = []

#         for el in soup.find_all(True):
#             text = el.get_text(strip=True)

#             if text == target_value:
#                 selector = build_css_selector(el)
#                 matches.append(("text", selector))

#             for attr in ["href", "src", "content"]:
#                 if el.get(attr) == target_value:
#                     selector = build_css_selector(el)
#                     matches.append((attr, selector))

#         if matches:
#             attr, selector = sorted(matches, key=lambda x: len(x[1]))[0]
#             confidence = "high"
#         else:
#             attr, selector = "", ""
#             confidence = "missing"

#         rows.append({
#             "field": field,
#             "selector": selector,
#             "attr": attr,
#             "confidence": confidence
#         })

#     return pd.DataFrame(rows)


# def generate_parser_code(schema_df):
#     lines = [
#         "from bs4 import BeautifulSoup",
#         "",
#         "def parse(html: str) -> dict:",
#         "    soup = BeautifulSoup(html, 'html.parser')",
#         "    data = {}",
#         "",
#     ]

#     for _, row in schema_df.iterrows():
#         field = row["field"]
#         selector = row["selector"]
#         attr = row["attr"]

#         if not field or not selector or not attr:
#             continue

#         lines += [
#             f"    el = soup.select_one({repr(selector)})",
#             "    value = None",
#             "    if el:",
#             f"        if {repr(attr)} == 'text':",
#             "            value = el.get_text(strip=True)",
#             "        else:",
#             f"            value = el.get({repr(attr)})",
#             f"    data[{repr(field)}] = value",
#             "",
#         ]

#     lines += ["    return data", ""]
#     return "\n".join(lines)


# def run_generated_parser(code, html):
#     namespace = {}
#     exec(code, namespace)
#     return namespace["parse"](html)

# # =========================================================
# # ===================== UI LAYOUT =========================
# # =========================================================

# col_left, col_right = st.columns([1.1, 1])

# # =========================================================
# # LEFT PANEL — DATA INPUT
# # =========================================================

# with col_left:
#     st.subheader("📥 HTML Source")

#     registry = load_registry()
#     if registry:
#         df_reg = pd.DataFrame(registry)
#         selected = st.selectbox(
#             "Load existing HTML",
#             [""] + df_reg["id"].tolist()
#         )

#         if selected:
#             record = df_reg[df_reg["id"] == selected].iloc[0]
#             html_path = HTML_DIR / record["html_file"]
#             st.session_state.html = html_path.read_text(encoding="utf-8")
#             st.session_state.html_meta = record
#             st.success(f"Loaded {record['id']}")

#     url_input = st.text_input("Source URL (optional)")
#     uploaded_html = st.file_uploader("Upload HTML", type=["html", "htm"])
#     raw_html = st.text_area("Or paste HTML", height=160)

#     if st.button("💾 Store HTML"):
#         if uploaded_html:
#             html = uploaded_html.read().decode("utf-8", errors="ignore")
#             entry, _ = store_html_with_registry(html, url_input)
#             st.session_state.html = html
#             st.session_state.html_meta = entry
#             st.success(f"Stored as {entry['id']}")

#         elif raw_html.strip():
#             entry, _ = store_html_with_registry(raw_html, url_input)
#             st.session_state.html = raw_html
#             st.session_state.html_meta = entry
#             st.success(f"Stored as {entry['id']}")

#         else:
#             st.warning("Provide HTML input.")

#     if st.session_state.html:
#         with st.expander("🔍 HTML Preview", expanded=False):
#             st.components.v1.html(st.session_state.html, height=250, scrolling=True)

#     st.divider()
#     st.subheader("📥 Target JSON")

#     uploaded_json = st.file_uploader("Upload JSON", type=["json"])
#     raw_json = st.text_area("Or paste JSON", height=160)

#     if st.button("📂 Load JSON"):
#         try:
#             if uploaded_json:
#                 st.session_state.target_json = json.loads(
#                     uploaded_json.read().decode("utf-8")
#                 )
#             elif raw_json.strip():
#                 st.session_state.target_json = json.loads(raw_json)
#             else:
#                 st.warning("Provide JSON input.")
#                 st.stop()

#             st.success("JSON Loaded")

#         except Exception as e:
#             st.error(f"Invalid JSON: {e}")

#     if st.session_state.target_json:
#         with st.expander("🧾 JSON Preview", expanded=False):
#             st.json(st.session_state.target_json)

# # =========================================================
# # RIGHT PANEL — PIPELINE
# # =========================================================

# with col_right:
#     st.subheader("🤖 Schema Inference")

#     if st.button("✨ Infer Schema"):
#         if not st.session_state.html:
#             st.warning("HTML not loaded.")
#         elif not st.session_state.target_json:
#             st.warning("JSON not loaded.")
#         else:
#             st.session_state.schema = infer_schema_from_html_json(
#                 st.session_state.html,
#                 st.session_state.target_json
#             )
#             st.success("Schema inferred")

#     st.data_editor(
#         st.session_state.schema,
#         use_container_width=True,
#         num_rows="dynamic"
#     )

#     st.divider()
#     st.subheader("⚙️ Python Parser")

#     if st.button("🧬 Generate Parser"):
#         if st.session_state.schema.empty:
#             st.warning("Schema is empty.")
#         else:
#             st.session_state.generated_code = generate_parser_code(
#                 st.session_state.schema
#             )

#     if st.session_state.generated_code:
#         st.code(st.session_state.generated_code, language="python")

#         st.download_button(
#             "⬇️ Download parser.py",
#             st.session_state.generated_code,
#             file_name="parser.py"
#         )

#     st.divider()
#     st.subheader("▶ Execute Parser")

#     if st.button("▶ Run Parser"):
#         if not st.session_state.generated_code:
#             st.warning("Generate parser first.")
#         else:
#             result = run_generated_parser(
#                 st.session_state.generated_code,
#                 st.session_state.html
#             )

#             st.success("Extraction Successful")
#             st.json(result)

#             output_path = OUTPUT_DIR / "output.json"
#             output_path.write_text(
#                 json.dumps(result, indent=2, ensure_ascii=False),
#                 encoding="utf-8",
#             )

#             st.download_button(
#                 "⬇️ Download output.json",
#                 json.dumps(result, indent=2),
#                 file_name="output.json",
#             )
```

## 📁 `pages/05_parser_lab.py`

```python
import streamlit as st
import pandas as pd
from bs4 import BeautifulSoup
from pathlib import Path
import json
from datetime import datetime

# =========================================================
# PATH CONFIG
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

HTML_DIR = DATA_DIR / "html"
PARSER_DIR = DATA_DIR / "parsers"
OUTPUT_DIR = DATA_DIR / "outputs"
REGISTRY_DIR = DATA_DIR / "registry"

HTML_REGISTRY = REGISTRY_DIR / "html_registry.json"
PARSER_REGISTRY = REGISTRY_DIR / "parser_registry.json"
RUN_REGISTRY = REGISTRY_DIR / "run_registry.json"

for d in [HTML_DIR, PARSER_DIR, OUTPUT_DIR, REGISTRY_DIR]:
    d.mkdir(parents=True, exist_ok=True)

for f in [HTML_REGISTRY, PARSER_REGISTRY, RUN_REGISTRY]:
    if not f.exists():
        f.write_text("[]", encoding="utf-8")

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🧠 Persistent Parser Lab",
    layout="wide"
)

st.title("🧠 HTML → Python → JSON Registry")
st.caption("Store and retrieve parsers and outputs with dropdowns")

# =========================================================
# REGISTRY UTILITIES
# =========================================================

def load_registry(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []


def save_registry(path: Path, data):
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def next_id(prefix: str, registry: list):
    if not registry:
        return f"{prefix}_0001"
    last = sorted(registry, key=lambda x: x["id"])[-1]["id"]
    num = int(last.split("_")[1]) + 1
    return f"{prefix}_{num:04d}"


# =========================================================
# STORAGE FUNCTIONS
# =========================================================

def store_html(html: str):
    registry = load_registry(HTML_REGISTRY)
    html_id = next_id("html", registry)

    filename = f"{html_id}.html"
    path = HTML_DIR / filename
    path.write_text(html, encoding="utf-8")

    entry = {
        "id": html_id,
        "file": filename,
        "timestamp": datetime.utcnow().isoformat(),
        "size_kb": round(path.stat().st_size / 1024, 2)
    }

    registry.append(entry)
    save_registry(HTML_REGISTRY, registry)

    return entry, html


def store_parser(code: str, html_id: str | None):
    registry = load_registry(PARSER_REGISTRY)
    parser_id = next_id("parser", registry)

    filename = f"{parser_id}.py"
    path = PARSER_DIR / filename
    path.write_text(code, encoding="utf-8")

    entry = {
        "id": parser_id,
        "file": filename,
        "html_id": html_id,
        "timestamp": datetime.utcnow().isoformat()
    }

    registry.append(entry)
    save_registry(PARSER_REGISTRY, registry)

    return entry


def store_run(result, parser_id: str, html_id: str):
    registry = load_registry(RUN_REGISTRY)
    run_id = next_id("run", registry)

    filename = f"{run_id}.json"
    path = OUTPUT_DIR / filename
    path.write_text(
        json.dumps(result, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    entry = {
        "id": run_id,
        "file": filename,
        "parser_id": parser_id,
        "html_id": html_id,
        "timestamp": datetime.utcnow().isoformat(),
        "rows": len(result) if isinstance(result, list) else 1
    }

    registry.append(entry)
    save_registry(RUN_REGISTRY, registry)

    return entry


# =========================================================
# PARSER ENGINE
# =========================================================

def generate_demo_parser():
    """
    Replace this later with schema-driven generator.
    """
    return """from bs4 import BeautifulSoup

def parse(html: str):
    soup = BeautifulSoup(html, 'html.parser')
    results = []

    for li in soup.select("li"):
        a = li.select_one("a")
        if not a:
            continue

        results.append({
            "name": li.get_text(strip=True),
            "link": a.get("href")
        })

    return results
"""


def run_parser(code: str, html: str):
    namespace = {}
    exec(code, namespace)
    return namespace["parse"](html)


# =========================================================
# SESSION STATE
# =========================================================

if "html" not in st.session_state:
    st.session_state.html = ""

if "html_meta" not in st.session_state:
    st.session_state.html_meta = None

if "parser_meta" not in st.session_state:
    st.session_state.parser_meta = None

if "generated_code" not in st.session_state:
    st.session_state.generated_code = ""


# =========================================================
# UI TABS
# =========================================================

tab_ingest, tab_execute, tab_registry = st.tabs(
    ["📥 Ingest", "▶ Execute", "📦 Registry"]
)

# =========================================================
# TAB 1 — INGEST
# =========================================================

with tab_ingest:
    st.subheader("📥 Upload HTML")

    uploaded_html = st.file_uploader("Upload HTML", type=["html", "htm"])
    raw_html = st.text_area("Or paste HTML", height=220)

    if st.button("💾 Store HTML"):
        if uploaded_html:
            html = uploaded_html.read().decode("utf-8", errors="ignore")
        elif raw_html.strip():
            html = raw_html
        else:
            st.warning("Please provide HTML.")
            st.stop()

        meta, html = store_html(html)
        st.session_state.html = html
        st.session_state.html_meta = meta

        st.success(f"Stored as {meta['id']}")

    st.divider()
    st.subheader("🧬 Generate Parser")

    if st.button("Generate Demo Parser"):
        code = generate_demo_parser()
        st.session_state.generated_code = code

        if st.session_state.html_meta:
            parser_meta = store_parser(
                code,
                st.session_state.html_meta["id"]
            )
            st.session_state.parser_meta = parser_meta
            st.success(f"Parser stored as {parser_meta['id']}")

    if st.session_state.generated_code:
        st.code(st.session_state.generated_code, language="python")

# =========================================================
# TAB 2 — EXECUTE
# =========================================================

with tab_execute:
    st.subheader("▶ Run Parser")

    if st.button("Run Parser"):
        if not st.session_state.generated_code:
            st.warning("Generate a parser first.")
            st.stop()

        result = run_parser(
            st.session_state.generated_code,
            st.session_state.html
        )

        st.success("Extraction successful")
        st.json(result)

        run_meta = store_run(
            result,
            st.session_state.parser_meta["id"],
            st.session_state.html_meta["id"]
        )

        st.success(f"Run stored as {run_meta['id']}")

# =========================================================
# TAB 3 — REGISTRY BROWSER
# =========================================================

with tab_registry:
    st.subheader("📂 Stored Parsers")

    if st.button("🔄 Refresh Parsers"):
        st.rerun()

    parsers = load_registry(PARSER_REGISTRY)

    if not parsers:
        st.info("No parsers stored yet.")
    else:
        df_parsers = pd.DataFrame(parsers)

        selected_parser = st.selectbox(
            "Select Parser",
            [""] + df_parsers["id"].tolist(),
            key="parser_select"
        )

        if selected_parser:
            row = df_parsers[df_parsers["id"] == selected_parser].iloc[0]
            parser_path = PARSER_DIR / row["file"]

            if parser_path.exists():
                code = parser_path.read_text(encoding="utf-8")
                st.code(code, language="python")
                st.success(f"Loaded {row['file']}")
            else:
                st.error("Parser file missing on disk.")

    st.divider()
    st.subheader("📊 Stored Outputs")

    if st.button("🔄 Refresh Outputs"):
        st.rerun()

    runs = load_registry(RUN_REGISTRY)

    if not runs:
        st.info("No outputs stored yet.")
    else:
        df_runs = pd.DataFrame(runs)

        selected_run = st.selectbox(
            "Select Run",
            [""] + df_runs["id"].tolist(),
            key="run_select"
        )

        if selected_run:
            row = df_runs[df_runs["id"] == selected_run].iloc[0]
            output_path = OUTPUT_DIR / row["file"]

            if output_path.exists():
                data = json.loads(output_path.read_text(encoding="utf-8"))
                st.json(data)

                st.info(
                    f"Parser: {row['parser_id']} | "
                    f"HTML: {row['html_id']} | "
                    f"Rows: {row['rows']}"
                )
            else:
                st.error("Output file missing on disk.")


# import streamlit as st
# import pandas as pd
# from bs4 import BeautifulSoup
# from pathlib import Path
# import json
# from datetime import datetime

# # =========================================================
# # PATH CONFIG
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parents[1]
# DATA_DIR = BASE_DIR / "data"

# HTML_DIR = DATA_DIR / "html"
# PARSER_DIR = DATA_DIR / "parsers"
# OUTPUT_DIR = DATA_DIR / "outputs"
# REGISTRY_DIR = DATA_DIR / "registry"

# HTML_REGISTRY = REGISTRY_DIR / "html_registry.json"
# PARSER_REGISTRY = REGISTRY_DIR / "parser_registry.json"
# RUN_REGISTRY = REGISTRY_DIR / "run_registry.json"

# for d in [HTML_DIR, PARSER_DIR, OUTPUT_DIR, REGISTRY_DIR]:
#     d.mkdir(parents=True, exist_ok=True)

# for f in [HTML_REGISTRY, PARSER_REGISTRY, RUN_REGISTRY]:
#     if not f.exists():
#         f.write_text("[]", encoding="utf-8")

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="🧠 Parser Lab",
#     layout="wide"
# )

# st.title("🧠 HTML → Python Parser → JSON Registry")
# st.caption("Persist HTML, Python parsers and extraction results with full traceability")

# # =========================================================
# # REGISTRY UTILITIES
# # =========================================================

# def load_registry(path: Path):
#     return json.loads(path.read_text(encoding="utf-8"))


# def save_registry(path: Path, data):
#     path.write_text(json.dumps(data, indent=2), encoding="utf-8")


# def next_id(prefix: str, registry: list):
#     if not registry:
#         return f"{prefix}_0001"
#     last = sorted(registry, key=lambda x: x["id"])[-1]["id"]
#     num = int(last.split("_")[1]) + 1
#     return f"{prefix}_{num:04d}"


# # =========================================================
# # STORAGE FUNCTIONS
# # =========================================================

# def store_html(html: str):
#     registry = load_registry(HTML_REGISTRY)
#     html_id = next_id("html", registry)

#     filename = f"{html_id}.html"
#     path = HTML_DIR / filename
#     path.write_text(html, encoding="utf-8")

#     entry = {
#         "id": html_id,
#         "file": filename,
#         "timestamp": datetime.utcnow().isoformat(),
#         "size_kb": round(path.stat().st_size / 1024, 2)
#     }

#     registry.append(entry)
#     save_registry(HTML_REGISTRY, registry)

#     return entry


# def store_parser(code: str, html_id: str | None):
#     registry = load_registry(PARSER_REGISTRY)
#     parser_id = next_id("parser", registry)

#     filename = f"{parser_id}.py"
#     path = PARSER_DIR / filename
#     path.write_text(code, encoding="utf-8")

#     entry = {
#         "id": parser_id,
#         "file": filename,
#         "html_id": html_id,
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(PARSER_REGISTRY, registry)

#     return entry


# def store_run(result, parser_id: str, html_id: str):
#     registry = load_registry(RUN_REGISTRY)
#     run_id = next_id("run", registry)

#     filename = f"{run_id}.json"
#     path = OUTPUT_DIR / filename
#     path.write_text(json.dumps(result, indent=2), encoding="utf-8")

#     entry = {
#         "id": run_id,
#         "file": filename,
#         "parser_id": parser_id,
#         "html_id": html_id,
#         "timestamp": datetime.utcnow().isoformat(),
#         "rows": len(result) if isinstance(result, list) else 1
#     }

#     registry.append(entry)
#     save_registry(RUN_REGISTRY, registry)

#     return entry


# # =========================================================
# # PARSER ENGINE
# # =========================================================

# def generate_parser():
#     """
#     Simple demo parser — replace with your schema generator later
#     """
#     return """from bs4 import BeautifulSoup

# def parse(html: str):
#     soup = BeautifulSoup(html, 'html.parser')
#     results = []

#     for li in soup.select("li"):
#         a = li.select_one("a")
#         if not a:
#             continue

#         results.append({
#             "name": li.get_text(strip=True),
#             "link": a.get("href")
#         })

#     return results
# """


# def run_parser(code: str, html: str):
#     namespace = {}
#     exec(code, namespace)
#     return namespace["parse"](html)


# # =========================================================
# # SESSION STATE
# # =========================================================

# if "html" not in st.session_state:
#     st.session_state.html = ""

# if "html_meta" not in st.session_state:
#     st.session_state.html_meta = None

# if "parser_meta" not in st.session_state:
#     st.session_state.parser_meta = None

# if "generated_code" not in st.session_state:
#     st.session_state.generated_code = ""


# # =========================================================
# # UI LAYOUT
# # =========================================================

# tab_ingest, tab_execute, tab_registry = st.tabs(
#     ["📥 Ingest", "▶ Execute", "📦 Registry"]
# )

# # =========================================================
# # TAB 1 — INGEST HTML + GENERATE PARSER
# # =========================================================

# with tab_ingest:
#     st.subheader("📥 Upload HTML")

#     uploaded_html = st.file_uploader("Upload HTML", type=["html", "htm"])
#     raw_html = st.text_area("Or paste HTML", height=200)

#     if st.button("💾 Store HTML"):
#         if uploaded_html:
#             html = uploaded_html.read().decode("utf-8", errors="ignore")
#         elif raw_html.strip():
#             html = raw_html
#         else:
#             st.warning("Please provide HTML.")
#             st.stop()

#         meta = store_html(html)
#         st.session_state.html = html
#         st.session_state.html_meta = meta

#         st.success(f"Stored as {meta['id']}")

#     st.divider()
#     st.subheader("🧬 Generate Parser")

#     if st.button("Generate Demo Parser"):
#         code = generate_parser()
#         st.session_state.generated_code = code

#         if st.session_state.html_meta:
#             parser_meta = store_parser(code, st.session_state.html_meta["id"])
#             st.session_state.parser_meta = parser_meta
#             st.success(f"Parser stored as {parser_meta['id']}")

#     if st.session_state.generated_code:
#         st.code(st.session_state.generated_code, language="python")

# # =========================================================
# # TAB 2 — EXECUTE PARSER
# # =========================================================

# with tab_execute:
#     st.subheader("▶ Run Parser")

#     if st.button("Run"):
#         if not st.session_state.generated_code:
#             st.warning("Generate a parser first.")
#             st.stop()

#         result = run_parser(
#             st.session_state.generated_code,
#             st.session_state.html
#         )

#         st.success("Extraction successful")
#         st.json(result)

#         run_meta = store_run(
#             result,
#             st.session_state.parser_meta["id"],
#             st.session_state.html_meta["id"]
#         )

#         st.success(f"Run stored as {run_meta['id']}")

# # =========================================================
# # TAB 3 — REGISTRY BROWSER
# # =========================================================

# with tab_registry:
#     st.subheader("📂 Stored Parsers")

#     parsers = load_registry(PARSER_REGISTRY)
#     if parsers:
#         df = pd.DataFrame(parsers)
#         selected = st.selectbox(
#             "Select Parser",
#             [""] + df["id"].tolist()
#         )

#         if selected:
#             row = df[df["id"] == selected].iloc[0]
#             code = (PARSER_DIR / row["file"]).read_text()
#             st.code(code, language="python")

#     st.divider()
#     st.subheader("📊 Stored Outputs")

#     runs = load_registry(RUN_REGISTRY)
#     if runs:
#         df = pd.DataFrame(runs)
#         selected = st.selectbox(
#             "Select Run",
#             [""] + df["id"].tolist()
#         )

#         if selected:
#             row = df[df["id"] == selected].iloc[0]
#             data = json.loads((OUTPUT_DIR / row["file"]).read_text())
#             st.json(data)

#             st.info(
#                 f"Parser: {row['parser_id']} | HTML: {row['html_id']} | Rows: {row['rows']}"
#             )
```

## 📁 `pages/06_parser_executor.py`

```python
import streamlit as st
from pathlib import Path
import json
from datetime import datetime

# =========================================================
# ABSOLUTE PATH CONFIG
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[1].absolute()
DATA_DIR = (BASE_DIR / "data").absolute()

HTML_DIR = (DATA_DIR / "html").absolute()
PARSER_DIR = (DATA_DIR / "parsers").absolute()
OUTPUT_DIR = (DATA_DIR / "outputs").absolute()
REGISTRY_DIR = (DATA_DIR / "registry").absolute()

HTML_REGISTRY = (REGISTRY_DIR / "html_registry.json").absolute()
PARSER_REGISTRY = (REGISTRY_DIR / "parser_registry.json").absolute()
OUTPUT_REGISTRY = (REGISTRY_DIR / "output_registry.json").absolute()

for d in [HTML_DIR, PARSER_DIR, OUTPUT_DIR, REGISTRY_DIR]:
    d.mkdir(parents=True, exist_ok=True)

for f in [HTML_REGISTRY, PARSER_REGISTRY, OUTPUT_REGISTRY]:
    if not f.exists():
        f.write_text("[]", encoding="utf-8")

# =========================================================
# SAFETY
# =========================================================

def safe_text(value):
    return value if isinstance(value, str) else ""

# =========================================================
# REGISTRY CORE
# =========================================================

def load_registry(path: Path):
    try:
        text = path.read_text(encoding="utf-8").strip()
        return json.loads(text) if text else []
    except Exception:
        return []


def save_registry(path: Path, data):
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


def next_id(prefix: str, registry: list):
    ids = [r.get("id") for r in registry if isinstance(r, dict) and r.get("id")]
    if not ids:
        return f"{prefix}_0001"
    last_id = sorted(ids)[-1]
    num = int(last_id.split("_")[1]) + 1
    return f"{prefix}_{num:04d}"

# =========================================================
# SAFE PATH RESOLUTION
# =========================================================

def resolve_path_safe(record: dict, base_dir: Path):
    try:
        if record.get("path"):
            return Path(record["path"])
        if record.get("file"):
            return (base_dir / record["file"]).absolute()
    except Exception:
        pass
    return None

# =========================================================
# STORAGE FUNCTIONS
# =========================================================

def store_html(html: str):
    registry = load_registry(HTML_REGISTRY)
    html_id = next_id("html", registry)

    filename = f"{html_id}.html"
    path = (HTML_DIR / filename).absolute()
    path.write_text(html, encoding="utf-8")

    entry = {
        "id": html_id,
        "file": filename,
        "path": str(path),
        "timestamp": datetime.utcnow().isoformat()
    }

    registry.append(entry)
    save_registry(HTML_REGISTRY, registry)
    return entry


def store_parser(code: str):
    registry = load_registry(PARSER_REGISTRY)
    parser_id = next_id("parser", registry)

    filename = f"{parser_id}.py"
    path = (PARSER_DIR / filename).absolute()
    path.write_text(code, encoding="utf-8")

    entry = {
        "id": parser_id,
        "file": filename,
        "path": str(path),
        "timestamp": datetime.utcnow().isoformat()
    }

    registry.append(entry)
    save_registry(PARSER_REGISTRY, registry)
    return entry


def store_output(result, html_id, parser_id):
    registry = load_registry(OUTPUT_REGISTRY)
    output_id = next_id("output", registry)

    filename = f"{output_id}.json"
    path = (OUTPUT_DIR / filename).absolute()

    path.write_text(
        json.dumps(result, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    entry = {
        "id": output_id,
        "file": filename,
        "path": str(path),
        "html_id": html_id,
        "parser_id": parser_id,
        "rows": len(result) if isinstance(result, list) else 1,
        "timestamp": datetime.utcnow().isoformat()
    }

    registry.append(entry)
    save_registry(OUTPUT_REGISTRY, registry)
    return entry

# =========================================================
# EXECUTION ENGINE
# =========================================================

def run_parser(code: str, html: str):
    namespace = {}
    exec(code, namespace)

    if "parse" not in namespace:
        raise RuntimeError("Python code must define parse(html)")

    return namespace["parse"](html)

# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "html": "",
    "parser_code": "",
    "html_meta": None,
    "parser_meta": None,
}

for k, v in defaults.items():
    if k not in st.session_state or not isinstance(st.session_state[k], type(v)):
        st.session_state[k] = v

# =========================================================
# UI
# =========================================================

st.set_page_config(page_title="🧪 Parser Workspace", layout="wide")
st.title("🧪 HTML + Python Workspace")
st.caption("Auto-store + persistent registry + zero friction execution")

col_html, col_py, col_exec = st.columns([1, 1, 1])

# =========================================================
# HTML PANEL
# =========================================================

with col_html:
    st.subheader("📄 HTML")

    html_registry_raw = load_registry(HTML_REGISTRY)
    html_records = []
    for r in html_registry_raw:
        path = resolve_path_safe(r, HTML_DIR)
        if path:
            r["_resolved_path"] = path
            html_records.append(r)

    html_ids = [""] + [r["id"] for r in html_records]

    selected_html = st.selectbox("Load existing HTML", html_ids)

    if selected_html:
        record = next(r for r in html_records if r["id"] == selected_html)
        path = record["_resolved_path"]

        if path.exists():
            st.session_state.html = path.read_text(encoding="utf-8")
            st.session_state.html_meta = record
        else:
            st.error(f"HTML file missing: {path}")

    uploaded_html = st.file_uploader("Upload HTML", type=["html", "htm"])

    if uploaded_html:
        st.session_state.html = uploaded_html.read().decode("utf-8", errors="ignore")
        st.session_state.html_meta = None

    st.session_state.html = st.text_area(
        "HTML Editor",
        safe_text(st.session_state.html),
        height=280
    )

# =========================================================
# PYTHON PANEL
# =========================================================

with col_py:
    st.subheader("🐍 Python Parser")

    parser_registry_raw = load_registry(PARSER_REGISTRY)
    parser_records = []
    for r in parser_registry_raw:
        path = resolve_path_safe(r, PARSER_DIR)
        if path:
            r["_resolved_path"] = path
            parser_records.append(r)

    parser_ids = [""] + [r["id"] for r in parser_records]

    selected_parser = st.selectbox("Load existing Parser", parser_ids)

    if selected_parser:
        record = next(r for r in parser_records if r["id"] == selected_parser)
        path = record["_resolved_path"]

        if path.exists():
            st.session_state.parser_code = path.read_text(encoding="utf-8")
            st.session_state.parser_meta = record
        else:
            st.error(f"Parser file missing: {path}")

    uploaded_py = st.file_uploader("Upload Python (.py)", type=["py"])

    if uploaded_py:
        st.session_state.parser_code = uploaded_py.read().decode("utf-8", errors="ignore")
        st.session_state.parser_meta = None

    st.session_state.parser_code = st.text_area(
        "Python Editor",
        safe_text(st.session_state.parser_code),
        height=280
    )

# =========================================================
# EXECUTION PANEL (AUTO STORE)
# =========================================================

with col_exec:
    st.subheader("▶ Execute")

    if st.button("▶ Run Parser"):
        if not safe_text(st.session_state.html).strip():
            st.warning("HTML is empty.")
            st.stop()

        if not safe_text(st.session_state.parser_code).strip():
            st.warning("Python parser is empty.")
            st.stop()

        try:
            # -----------------------------------
            # ✅ AUTO STORE HTML
            # -----------------------------------
            if not st.session_state.html_meta:
                html_meta = store_html(st.session_state.html)
                st.session_state.html_meta = html_meta
                st.info(f"Auto-stored HTML → {html_meta['id']}")

            # -----------------------------------
            # ✅ AUTO STORE PARSER
            # -----------------------------------
            if not st.session_state.parser_meta:
                parser_meta = store_parser(st.session_state.parser_code)
                st.session_state.parser_meta = parser_meta
                st.info(f"Auto-stored Parser → {parser_meta['id']}")

            # -----------------------------------
            # ▶ EXECUTE
            # -----------------------------------
            result = run_parser(
                st.session_state.parser_code,
                st.session_state.html
            )

            st.success("Execution successful")
            st.json(result)

            # -----------------------------------
            # ✅ ALWAYS STORE OUTPUT
            # -----------------------------------
            output_meta = store_output(
                result,
                st.session_state.html_meta["id"],
                st.session_state.parser_meta["id"]
            )

            st.success(f"Output saved → {output_meta['path']}")

        except Exception as e:
            st.error(f"Execution failed: {e}")


# import streamlit as st
# from pathlib import Path
# import json
# from datetime import datetime

# # =========================================================
# # PATH CONFIG
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parents[1]
# DATA_DIR = BASE_DIR / "data"

# HTML_DIR = DATA_DIR / "html"
# PARSER_DIR = DATA_DIR / "parsers"
# OUTPUT_DIR = DATA_DIR / "outputs"
# REGISTRY_DIR = DATA_DIR / "registry"

# HTML_REGISTRY = REGISTRY_DIR / "html_registry.json"
# PARSER_REGISTRY = REGISTRY_DIR / "parser_registry.json"
# OUTPUT_REGISTRY = REGISTRY_DIR / "output_registry.json"

# for d in [HTML_DIR, PARSER_DIR, OUTPUT_DIR, REGISTRY_DIR]:
#     d.mkdir(parents=True, exist_ok=True)

# for f in [HTML_REGISTRY, PARSER_REGISTRY, OUTPUT_REGISTRY]:
#     if not f.exists():
#         f.write_text("[]", encoding="utf-8")

# # =========================================================
# # SAFETY
# # =========================================================

# def safe_text(value):
#     return value if isinstance(value, str) else ""

# # =========================================================
# # REGISTRY HELPERS
# # =========================================================

# def load_registry(path: Path):
#     try:
#         return json.loads(path.read_text(encoding="utf-8"))
#     except Exception:
#         return []


# def save_registry(path: Path, data):
#     path.write_text(json.dumps(data, indent=2), encoding="utf-8")


# def next_id(prefix: str, registry: list):
#     if not registry:
#         return f"{prefix}_0001"
#     last = sorted(registry, key=lambda x: x["id"])[-1]["id"]
#     num = int(last.split("_")[1]) + 1
#     return f"{prefix}_{num:04d}"

# # =========================================================
# # STORAGE FUNCTIONS
# # =========================================================

# def store_html(html: str):
#     registry = load_registry(HTML_REGISTRY)
#     html_id = next_id("html", registry)

#     filename = f"{html_id}.html"
#     path = HTML_DIR / filename
#     path.write_text(html, encoding="utf-8")

#     entry = {
#         "id": html_id,
#         "file": filename,
#         "path": str(path),
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(HTML_REGISTRY, registry)
#     return entry


# def store_parser(code: str):
#     registry = load_registry(PARSER_REGISTRY)
#     parser_id = next_id("parser", registry)

#     filename = f"{parser_id}.py"
#     path = PARSER_DIR / filename
#     path.write_text(code, encoding="utf-8")

#     entry = {
#         "id": parser_id,
#         "file": filename,
#         "path": str(path),
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(PARSER_REGISTRY, registry)
#     return entry


# def store_output(result, html_id, parser_id):
#     registry = load_registry(OUTPUT_REGISTRY)
#     output_id = next_id("output", registry)

#     filename = f"{output_id}.json"
#     path = OUTPUT_DIR / filename
#     path.write_text(
#         json.dumps(result, indent=2, ensure_ascii=False),
#         encoding="utf-8"
#     )

#     entry = {
#         "id": output_id,
#         "file": filename,
#         "path": str(path),
#         "html_id": html_id,
#         "parser_id": parser_id,
#         "rows": len(result) if isinstance(result, list) else 1,
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(OUTPUT_REGISTRY, registry)
#     return entry


# # =========================================================
# # EXECUTION ENGINE
# # =========================================================

# def run_parser(code: str, html: str):
#     namespace = {}
#     exec(code, namespace)

#     if "parse" not in namespace:
#         raise RuntimeError("Python must define parse(html)")

#     return namespace["parse"](html)

# # =========================================================
# # SESSION STATE
# # =========================================================

# defaults = {
#     "html": "",
#     "parser_code": "",
#     "html_meta": None,
#     "parser_meta": None,
# }

# for k, v in defaults.items():
#     if k not in st.session_state or not isinstance(st.session_state[k], type(v)):
#         st.session_state[k] = v

# # =========================================================
# # UI
# # =========================================================

# st.set_page_config(page_title="🧪 Parser Workspace", layout="wide")
# st.title("🧪 HTML + Python Workspace")
# st.caption("Store HTML, Python parsers and JSON outputs with registry")

# col_html, col_py, col_exec = st.columns([1, 1, 1])

# # =========================================================
# # HTML PANEL
# # =========================================================

# with col_html:
#     st.subheader("📄 HTML")

#     html_registry = load_registry(HTML_REGISTRY)
#     html_ids = [""] + [r["id"] for r in html_registry]

#     selected_html = st.selectbox("Load existing HTML", html_ids)

#     if selected_html:
#         record = next(r for r in html_registry if r["id"] == selected_html)
#         st.session_state.html = Path(record["path"]).read_text(encoding="utf-8")
#         st.session_state.html_meta = record

#     uploaded_html = st.file_uploader("Upload HTML", type=["html", "htm"])

#     if uploaded_html:
#         st.session_state.html = uploaded_html.read().decode("utf-8", errors="ignore")
#         st.session_state.html_meta = None

#     st.session_state.html = st.text_area(
#         "HTML Editor",
#         safe_text(st.session_state.html),
#         height=280
#     )

#     if st.button("💾 Store HTML"):
#         if not safe_text(st.session_state.html).strip():
#             st.warning("HTML empty.")
#         else:
#             meta = store_html(st.session_state.html)
#             st.session_state.html_meta = meta
#             st.success(f"Stored as {meta['id']}")

# # =========================================================
# # PYTHON PANEL
# # =========================================================

# with col_py:
#     st.subheader("🐍 Python Parser")

#     parser_registry = load_registry(PARSER_REGISTRY)
#     parser_ids = [""] + [r["id"] for r in parser_registry]

#     selected_parser = st.selectbox("Load existing Parser", parser_ids)

#     if selected_parser:
#         record = next(r for r in parser_registry if r["id"] == selected_parser)
#         st.session_state.parser_code = Path(record["path"]).read_text(encoding="utf-8")
#         st.session_state.parser_meta = record

#     uploaded_py = st.file_uploader("Upload Python (.py)", type=["py"])

#     if uploaded_py:
#         st.session_state.parser_code = uploaded_py.read().decode("utf-8", errors="ignore")
#         st.session_state.parser_meta = None

#     st.session_state.parser_code = st.text_area(
#         "Python Editor",
#         safe_text(st.session_state.parser_code),
#         height=280
#     )

#     if st.button("💾 Store Parser"):
#         if not safe_text(st.session_state.parser_code).strip():
#             st.warning("Parser empty.")
#         else:
#             meta = store_parser(st.session_state.parser_code)
#             st.session_state.parser_meta = meta
#             st.success(f"Stored as {meta['id']}")

# # =========================================================
# # EXECUTION PANEL
# # =========================================================

# with col_exec:
#     st.subheader("▶ Execute")

#     if st.button("▶ Run Parser"):
#         if not safe_text(st.session_state.html).strip():
#             st.warning("HTML is empty.")
#             st.stop()

#         if not safe_text(st.session_state.parser_code).strip():
#             st.warning("Python parser is empty.")
#             st.stop()

#         try:
#             result = run_parser(
#                 st.session_state.parser_code,
#                 st.session_state.html
#             )

#             st.success("Execution successful")
#             st.json(result)

#             if st.session_state.html_meta and st.session_state.parser_meta:
#                 output_meta = store_output(
#                     result,
#                     st.session_state.html_meta["id"],
#                     st.session_state.parser_meta["id"]
#                 )

#                 st.success(f"Saved as {output_meta['id']}")

#         except Exception as e:
#             st.error(f"Execution failed: {e}")


# import streamlit as st
# import pandas as pd
# from pathlib import Path
# import json
# from datetime import datetime

# # =========================================================
# # PATH CONFIG
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parents[1]
# DATA_DIR = BASE_DIR / "data"

# HTML_DIR = DATA_DIR / "html"
# PARSER_DIR = DATA_DIR / "parsers"
# OUTPUT_DIR = DATA_DIR / "outputs"
# REGISTRY_DIR = DATA_DIR / "registry"

# HTML_REGISTRY = REGISTRY_DIR / "html_registry.json"
# PARSER_REGISTRY = REGISTRY_DIR / "parser_registry.json"
# RUN_REGISTRY = REGISTRY_DIR / "run_registry.json"

# for d in [HTML_DIR, PARSER_DIR, OUTPUT_DIR, REGISTRY_DIR]:
#     d.mkdir(parents=True, exist_ok=True)

# for f in [HTML_REGISTRY, PARSER_REGISTRY, RUN_REGISTRY]:
#     if not f.exists():
#         f.write_text("[]", encoding="utf-8")

# # =========================================================
# # SAFETY
# # =========================================================

# def safe_text(value):
#     return value if isinstance(value, str) else ""

# # =========================================================
# # REGISTRY HELPERS
# # =========================================================

# def load_registry(path: Path):
#     try:
#         return json.loads(path.read_text(encoding="utf-8"))
#     except Exception:
#         return []


# def save_registry(path: Path, data):
#     path.write_text(json.dumps(data, indent=2), encoding="utf-8")


# def next_id(prefix: str, registry: list):
#     if not registry:
#         return f"{prefix}_0001"
#     last = sorted(registry, key=lambda x: x["id"])[-1]["id"]
#     num = int(last.split("_")[1]) + 1
#     return f"{prefix}_{num:04d}"

# # =========================================================
# # STORAGE
# # =========================================================

# def store_html(html: str):
#     registry = load_registry(HTML_REGISTRY)
#     html_id = next_id("html", registry)

#     filename = f"{html_id}.html"
#     path = HTML_DIR / filename
#     path.write_text(html, encoding="utf-8")

#     entry = {
#         "id": html_id,
#         "file": filename,
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(HTML_REGISTRY, registry)

#     return entry


# def store_parser(code: str):
#     registry = load_registry(PARSER_REGISTRY)
#     parser_id = next_id("parser", registry)

#     filename = f"{parser_id}.py"
#     path = PARSER_DIR / filename
#     path.write_text(code, encoding="utf-8")

#     entry = {
#         "id": parser_id,
#         "file": filename,
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(PARSER_REGISTRY, registry)

#     return entry


# def store_run(result, parser_id, html_id):
#     registry = load_registry(RUN_REGISTRY)
#     run_id = next_id("run", registry)

#     filename = f"{run_id}.json"
#     path = OUTPUT_DIR / filename
#     path.write_text(json.dumps(result, indent=2), encoding="utf-8")

#     entry = {
#         "id": run_id,
#         "file": filename,
#         "parser_id": parser_id,
#         "html_id": html_id,
#         "timestamp": datetime.utcnow().isoformat(),
#         "rows": len(result) if isinstance(result, list) else 1
#     }

#     registry.append(entry)
#     save_registry(RUN_REGISTRY, registry)

#     return entry

# # =========================================================
# # EXECUTION ENGINE
# # =========================================================

# def run_parser(code: str, html: str):
#     namespace = {}
#     exec(code, namespace)

#     if "parse" not in namespace:
#         raise RuntimeError("Python must define parse(html)")

#     return namespace["parse"](html)

# # =========================================================
# # SESSION STATE INITIALIZATION
# # =========================================================

# defaults = {
#     "html": "",
#     "parser_code": "",
#     "html_meta": None,
#     "parser_meta": None,
# }

# for k, v in defaults.items():
#     if k not in st.session_state or not isinstance(st.session_state[k], type(v)):
#         st.session_state[k] = v

# # =========================================================
# # UI
# # =========================================================

# st.set_page_config(page_title="🧪 Parser Workspace", layout="wide")
# st.title("🧪 HTML + Python Workspace")
# st.caption("Load, edit, execute and store parsers in one screen")

# col_html, col_py, col_exec = st.columns([1, 1, 1])

# # =========================================================
# # HTML PANEL
# # =========================================================

# with col_html:
#     st.subheader("📄 HTML")

#     html_registry = load_registry(HTML_REGISTRY)
#     html_ids = [""] + [r["id"] for r in html_registry]

#     selected_html = st.selectbox(
#         "Load existing HTML",
#         html_ids,
#         key="html_dropdown"
#     )

#     if selected_html:
#         record = next(r for r in html_registry if r["id"] == selected_html)
#         st.session_state.html = (HTML_DIR / record["file"]).read_text(encoding="utf-8")
#         st.session_state.html_meta = record

#     uploaded_html = st.file_uploader(
#         "Upload HTML",
#         type=["html", "htm"],
#         key="html_upload"
#     )

#     if uploaded_html:
#         st.session_state.html = uploaded_html.read().decode("utf-8", errors="ignore")
#         st.session_state.html_meta = None

#     st.session_state.html = st.text_area(
#         "HTML Editor",
#         safe_text(st.session_state.html),
#         height=280,
#         key="html_editor"
#     )

#     if st.button("💾 Store HTML"):
#         if not safe_text(st.session_state.html).strip():
#             st.warning("HTML empty.")
#         else:
#             meta = store_html(st.session_state.html)
#             st.session_state.html_meta = meta
#             st.success(f"Stored as {meta['id']}")

# # =========================================================
# # PYTHON PANEL
# # =========================================================

# with col_py:
#     st.subheader("🐍 Python Parser")

#     parser_registry = load_registry(PARSER_REGISTRY)
#     parser_ids = [""] + [r["id"] for r in parser_registry]

#     selected_parser = st.selectbox(
#         "Load existing Parser",
#         parser_ids,
#         key="parser_dropdown"
#     )

#     if selected_parser:
#         record = next(r for r in parser_registry if r["id"] == selected_parser)
#         st.session_state.parser_code = (PARSER_DIR / record["file"]).read_text(encoding="utf-8")
#         st.session_state.parser_meta = record

#     uploaded_py = st.file_uploader(
#         "Upload Python (.py)",
#         type=["py"],
#         key="py_upload"
#     )

#     if uploaded_py:
#         st.session_state.parser_code = uploaded_py.read().decode("utf-8", errors="ignore")
#         st.session_state.parser_meta = None

#     st.session_state.parser_code = st.text_area(
#         "Python Editor",
#         safe_text(st.session_state.parser_code),
#         height=280,
#         key="py_editor"
#     )

#     if st.button("💾 Store Parser"):
#         if not safe_text(st.session_state.parser_code).strip():
#             st.warning("Parser empty.")
#         else:
#             meta = store_parser(st.session_state.parser_code)
#             st.session_state.parser_meta = meta
#             st.success(f"Stored as {meta['id']}")

# # =========================================================
# # EXECUTION PANEL
# # =========================================================

# with col_exec:
#     st.subheader("▶ Execute")

#     if st.button("▶ Run Parser"):
#         if not safe_text(st.session_state.html).strip():
#             st.warning("HTML is empty.")
#             st.stop()

#         if not safe_text(st.session_state.parser_code).strip():
#             st.warning("Python parser is empty.")
#             st.stop()

#         try:
#             result = run_parser(
#                 st.session_state.parser_code,
#                 st.session_state.html
#             )

#             st.success("Execution successful")
#             st.json(result)

#             if st.session_state.html_meta and st.session_state.parser_meta:
#                 run_meta = store_run(
#                     result,
#                     st.session_state.parser_meta["id"],
#                     st.session_state.html_meta["id"]
#                 )
#                 st.success(f"Run stored as {run_meta['id']}")

#         except Exception as e:
#             st.error(f"Execution failed: {e}")


# import streamlit as st
# import pandas as pd
# from pathlib import Path
# import json
# from datetime import datetime

# # =========================================================
# # PATH CONFIG
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parents[1]
# DATA_DIR = BASE_DIR / "data"

# HTML_DIR = DATA_DIR / "html"
# PARSER_DIR = DATA_DIR / "parsers"
# OUTPUT_DIR = DATA_DIR / "outputs"
# REGISTRY_DIR = DATA_DIR / "registry"

# HTML_REGISTRY = REGISTRY_DIR / "html_registry.json"
# PARSER_REGISTRY = REGISTRY_DIR / "parser_registry.json"
# RUN_REGISTRY = REGISTRY_DIR / "run_registry.json"

# for d in [HTML_DIR, PARSER_DIR, OUTPUT_DIR, REGISTRY_DIR]:
#     d.mkdir(parents=True, exist_ok=True)

# for f in [HTML_REGISTRY, PARSER_REGISTRY, RUN_REGISTRY]:
#     if not f.exists():
#         f.write_text("[]", encoding="utf-8")

# # =========================================================
# # REGISTRY HELPERS
# # =========================================================

# def load_registry(path: Path):
#     try:
#         return json.loads(path.read_text(encoding="utf-8"))
#     except Exception:
#         return []


# def save_registry(path: Path, data):
#     path.write_text(json.dumps(data, indent=2), encoding="utf-8")


# def next_id(prefix: str, registry: list):
#     if not registry:
#         return f"{prefix}_0001"
#     last = sorted(registry, key=lambda x: x["id"])[-1]["id"]
#     num = int(last.split("_")[1]) + 1
#     return f"{prefix}_{num:04d}"


# # =========================================================
# # STORAGE
# # =========================================================

# def store_html(html: str):
#     registry = load_registry(HTML_REGISTRY)
#     html_id = next_id("html", registry)

#     filename = f"{html_id}.html"
#     path = HTML_DIR / filename
#     path.write_text(html, encoding="utf-8")

#     entry = {
#         "id": html_id,
#         "file": filename,
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(HTML_REGISTRY, registry)

#     return entry


# def store_parser(code: str):
#     registry = load_registry(PARSER_REGISTRY)
#     parser_id = next_id("parser", registry)

#     filename = f"{parser_id}.py"
#     path = PARSER_DIR / filename
#     path.write_text(code, encoding="utf-8")

#     entry = {
#         "id": parser_id,
#         "file": filename,
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(PARSER_REGISTRY, registry)

#     return entry


# def store_run(result, parser_id, html_id):
#     registry = load_registry(RUN_REGISTRY)
#     run_id = next_id("run", registry)

#     filename = f"{run_id}.json"
#     path = OUTPUT_DIR / filename
#     path.write_text(json.dumps(result, indent=2), encoding="utf-8")

#     entry = {
#         "id": run_id,
#         "file": filename,
#         "parser_id": parser_id,
#         "html_id": html_id,
#         "timestamp": datetime.utcnow().isoformat(),
#         "rows": len(result) if isinstance(result, list) else 1
#     }

#     registry.append(entry)
#     save_registry(RUN_REGISTRY, registry)

#     return entry


# # =========================================================
# # EXECUTION ENGINE
# # =========================================================

# def run_parser(code: str, html: str):
#     namespace = {}
#     exec(code, namespace)

#     if "parse" not in namespace:
#         raise RuntimeError("Python code must define parse(html)")

#     return namespace["parse"](html)


# # =========================================================
# # SESSION STATE
# # =========================================================

# defaults = {
#     "html": "",
#     "parser_code": "",
#     "html_meta": None,
#     "parser_meta": None,
# }

# for k, v in defaults.items():
#     if k not in st.session_state:
#         st.session_state[k] = v


# # =========================================================
# # UI
# # =========================================================

# st.set_page_config(page_title="🧪 Parser Workspace", layout="wide")
# st.title("🧪 HTML + Python Workspace")
# st.caption("Load, edit, execute and store parsers in one place")

# col_html, col_py, col_exec = st.columns([1, 1, 1])

# # =========================================================
# # HTML PANEL
# # =========================================================

# with col_html:
#     st.subheader("📄 HTML")

#     html_registry = load_registry(HTML_REGISTRY)
#     html_ids = [""] + [r["id"] for r in html_registry]

#     selected_html = st.selectbox(
#         "Load existing HTML",
#         html_ids,
#         key="html_dropdown"
#     )

#     if selected_html:
#         record = next(r for r in html_registry if r["id"] == selected_html)
#         html_text = (HTML_DIR / record["file"]).read_text(encoding="utf-8")
#         st.session_state.html = html_text
#         st.session_state.html_meta = record

#     uploaded_html = st.file_uploader(
#         "Upload HTML",
#         type=["html", "htm"],
#         key="html_upload"
#     )

#     if uploaded_html:
#         st.session_state.html = uploaded_html.read().decode("utf-8", errors="ignore")
#         st.session_state.html_meta = None

#     st.text_area(
#         "HTML Editor",
#         st.session_state.html,
#         height=280,
#         key="html_editor"
#     )

#     if st.button("💾 Store HTML"):
#         if not st.session_state.html.strip():
#             st.warning("HTML empty.")
#         else:
#             meta = store_html(st.session_state.html)
#             st.session_state.html_meta = meta
#             st.success(f"Stored as {meta['id']}")

# # =========================================================
# # PYTHON PANEL
# # =========================================================

# with col_py:
#     st.subheader("🐍 Python Parser")

#     parser_registry = load_registry(PARSER_REGISTRY)
#     parser_ids = [""] + [r["id"] for r in parser_registry]

#     selected_parser = st.selectbox(
#         "Load existing Parser",
#         parser_ids,
#         key="parser_dropdown"
#     )

#     if selected_parser:
#         record = next(r for r in parser_registry if r["id"] == selected_parser)
#         code = (PARSER_DIR / record["file"]).read_text(encoding="utf-8")
#         st.session_state.parser_code = code
#         st.session_state.parser_meta = record

#     uploaded_py = st.file_uploader(
#         "Upload Python (.py)",
#         type=["py"],
#         key="py_upload"
#     )

#     if uploaded_py:
#         st.session_state.parser_code = uploaded_py.read().decode("utf-8", errors="ignore")
#         st.session_state.parser_meta = None

#     st.text_area(
#         "Python Editor",
#         st.session_state.parser_code,
#         height=280,
#         key="py_editor"
#     )

#     if st.button("💾 Store Parser"):
#         if not st.session_state.parser_code.strip():
#             st.warning("Parser empty.")
#         else:
#             meta = store_parser(st.session_state.parser_code)
#             st.session_state.parser_meta = meta
#             st.success(f"Stored as {meta['id']}")

# # =========================================================
# # EXECUTION PANEL
# # =========================================================

# with col_exec:
#     st.subheader("▶ Execute")

#     if st.button("▶ Run Parser"):
#         if not st.session_state.html.strip():
#             st.warning("HTML is empty.")
#             st.stop()

#         if not st.session_state.parser_code.strip():
#             st.warning("Python parser is empty.")
#             st.stop()

#         try:
#             result = run_parser(
#                 st.session_state.parser_code,
#                 st.session_state.html
#             )

#             st.success("Execution successful")
#             st.json(result)

#             if st.session_state.html_meta and st.session_state.parser_meta:
#                 run_meta = store_run(
#                     result,
#                     st.session_state.parser_meta["id"],
#                     st.session_state.html_meta["id"]
#                 )
#                 st.success(f"Run stored as {run_meta['id']}")

#         except Exception as e:
#             st.error(f"Execution failed: {e}")



# import streamlit as st
# import pandas as pd
# from pathlib import Path
# import json
# from datetime import datetime

# # =========================================================
# # PATH CONFIG
# # =========================================================

# BASE_DIR = Path(__file__).resolve().parents[1]
# DATA_DIR = BASE_DIR / "data"

# HTML_DIR = DATA_DIR / "html"
# PARSER_DIR = DATA_DIR / "parsers"
# OUTPUT_DIR = DATA_DIR / "outputs"
# REGISTRY_DIR = DATA_DIR / "registry"

# HTML_REGISTRY = REGISTRY_DIR / "html_registry.json"
# PARSER_REGISTRY = REGISTRY_DIR / "parser_registry.json"
# RUN_REGISTRY = REGISTRY_DIR / "run_registry.json"

# for d in [HTML_DIR, PARSER_DIR, OUTPUT_DIR, REGISTRY_DIR]:
#     d.mkdir(parents=True, exist_ok=True)

# for f in [HTML_REGISTRY, PARSER_REGISTRY, RUN_REGISTRY]:
#     if not f.exists():
#         f.write_text("[]", encoding="utf-8")

# # =========================================================
# # UTILITIES
# # =========================================================

# def load_registry(path: Path):
#     try:
#         return json.loads(path.read_text(encoding="utf-8"))
#     except Exception:
#         return []


# def save_registry(path: Path, data):
#     path.write_text(json.dumps(data, indent=2), encoding="utf-8")


# def next_id(prefix: str, registry: list):
#     if not registry:
#         return f"{prefix}_0001"
#     last = sorted(registry, key=lambda x: x["id"])[-1]["id"]
#     num = int(last.split("_")[1]) + 1
#     return f"{prefix}_{num:04d}"


# # =========================================================
# # STORAGE
# # =========================================================

# def store_html(html: str):
#     registry = load_registry(HTML_REGISTRY)
#     html_id = next_id("html", registry)

#     filename = f"{html_id}.html"
#     path = HTML_DIR / filename
#     path.write_text(html, encoding="utf-8")

#     entry = {
#         "id": html_id,
#         "file": filename,
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(HTML_REGISTRY, registry)

#     return entry, path


# def store_parser(code: str):
#     registry = load_registry(PARSER_REGISTRY)
#     parser_id = next_id("parser", registry)

#     filename = f"{parser_id}.py"
#     path = PARSER_DIR / filename
#     path.write_text(code, encoding="utf-8")

#     entry = {
#         "id": parser_id,
#         "file": filename,
#         "timestamp": datetime.utcnow().isoformat()
#     }

#     registry.append(entry)
#     save_registry(PARSER_REGISTRY, registry)

#     return entry, path


# def store_run(result, parser_id, html_id):
#     registry = load_registry(RUN_REGISTRY)
#     run_id = next_id("run", registry)

#     filename = f"{run_id}.json"
#     path = OUTPUT_DIR / filename
#     path.write_text(json.dumps(result, indent=2), encoding="utf-8")

#     entry = {
#         "id": run_id,
#         "file": filename,
#         "parser_id": parser_id,
#         "html_id": html_id,
#         "timestamp": datetime.utcnow().isoformat(),
#         "rows": len(result) if isinstance(result, list) else 1
#     }

#     registry.append(entry)
#     save_registry(RUN_REGISTRY, registry)

#     return entry, path


# # =========================================================
# # EXECUTION ENGINE
# # =========================================================

# def run_uploaded_parser(code: str, html: str):
#     namespace = {}
#     exec(code, namespace)

#     if "parse" not in namespace:
#         raise RuntimeError("Uploaded Python must define parse(html)")

#     return namespace["parse"](html)


# # =========================================================
# # UI
# # =========================================================

# st.set_page_config(page_title="🧪 Parser Executor", layout="wide")
# st.title("🧪 Upload Python Parser + HTML Executor")

# tab_upload, tab_execute, tab_registry = st.tabs(
#     ["📤 Upload", "▶ Execute", "📦 Registry"]
# )

# # =========================================================
# # SESSION STATE
# # =========================================================

# if "html" not in st.session_state:
#     st.session_state.html = None

# if "html_meta" not in st.session_state:
#     st.session_state.html_meta = None

# if "parser_code" not in st.session_state:
#     st.session_state.parser_code = None

# if "parser_meta" not in st.session_state:
#     st.session_state.parser_meta = None


# # =========================================================
# # TAB 1 — UPLOAD
# # =========================================================

# with tab_upload:
#     st.subheader("📄 Upload HTML")

#     uploaded_html = st.file_uploader("Upload HTML", type=["html", "htm"])

#     if uploaded_html:
#         html = uploaded_html.read().decode("utf-8", errors="ignore")
#         st.session_state.html = html
#         st.success("HTML loaded into memory")

#     st.divider()
#     st.subheader("🐍 Upload Python Parser")

#     uploaded_py = st.file_uploader("Upload Python (.py)", type=["py"])

#     if uploaded_py:
#         code = uploaded_py.read().decode("utf-8", errors="ignore")
#         st.session_state.parser_code = code
#         st.code(code, language="python")

#     st.divider()
#     if st.button("💾 Store HTML + Python"):
#         if not st.session_state.html or not st.session_state.parser_code:
#             st.warning("Upload both HTML and Python first.")
#             st.stop()

#         html_meta, _ = store_html(st.session_state.html)
#         parser_meta, _ = store_parser(st.session_state.parser_code)

#         st.session_state.html_meta = html_meta
#         st.session_state.parser_meta = parser_meta

#         st.success(
#             f"Stored HTML → {html_meta['id']} | "
#             f"Parser → {parser_meta['id']}"
#         )

# # =========================================================
# # TAB 2 — EXECUTE
# # =========================================================

# with tab_execute:
#     st.subheader("▶ Execute Parser")

#     if st.button("Run Parser on HTML"):
#         if not st.session_state.html_meta or not st.session_state.parser_meta:
#             st.warning("Upload and store HTML + Python first.")
#             st.stop()

#         try:
#             result = run_uploaded_parser(
#                 st.session_state.parser_code,
#                 st.session_state.html
#             )

#             st.success("Execution successful")
#             st.json(result)

#             run_meta, _ = store_run(
#                 result,
#                 st.session_state.parser_meta["id"],
#                 st.session_state.html_meta["id"]
#             )

#             st.success(f"Run stored as {run_meta['id']}")

#         except Exception as e:
#             st.error(f"Execution failed: {e}")

# # =========================================================
# # TAB 3 — REGISTRY
# # =========================================================

# with tab_registry:
#     st.subheader("🐍 Stored Parsers")

#     if st.button("🔄 Refresh Parsers"):
#         st.rerun()

#     parsers = load_registry(PARSER_REGISTRY)

#     if parsers:
#         df = pd.DataFrame(parsers)
#         selected = st.selectbox(
#             "Select Parser",
#             [""] + df["id"].tolist(),
#             key="parser_select"
#         )

#         if selected:
#             row = df[df["id"] == selected].iloc[0]
#             code = (PARSER_DIR / row["file"]).read_text()
#             st.code(code, language="python")

#     else:
#         st.info("No parsers stored yet.")

#     st.divider()
#     st.subheader("📊 Stored Outputs")

#     if st.button("🔄 Refresh Outputs"):
#         st.rerun()

#     runs = load_registry(RUN_REGISTRY)

#     if runs:
#         df = pd.DataFrame(runs)
#         selected = st.selectbox(
#             "Select Run",
#             [""] + df["id"].tolist(),
#             key="run_select"
#         )

#         if selected:
#             row = df[df["id"] == selected].iloc[0]
#             data = json.loads((OUTPUT_DIR / row["file"]).read_text())
#             st.json(data)

#             st.info(
#                 f"Parser: {row['parser_id']} | "
#                 f"HTML: {row['html_id']} | "
#                 f"Rows: {row['rows']}"
#             )
#     else:
#         st.info("No outputs stored yet.")
```

## 📁 `pages/07_html_parser.py`

```python
import json
import csv
from pathlib import Path
from datetime import datetime
import streamlit as st
from bs4 import BeautifulSoup, NavigableString, Tag

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🧩 HTML Structured Parser",
    layout="wide"
)

st.title("🧩 HTML → Structured Dataset Builder")
st.caption("Parse HTML into structured JSON, CSV, and maintain a registry index")

# =========================================================
# PATH CONFIG
# =========================================================

HTML_DIR = Path("data/html")
PARSED_DIR = Path("data/html_parsed")
JSON_DIR = PARSED_DIR / "json"
CSV_DIR = PARSED_DIR / "csv"
REGISTRY_FILE = PARSED_DIR / "registry.json"

for p in [HTML_DIR, JSON_DIR, CSV_DIR]:
    p.mkdir(parents=True, exist_ok=True)

# =========================================================
# REGISTRY
# =========================================================

def load_registry():
    if REGISTRY_FILE.exists():
        try:
            return json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def save_registry(registry):
    REGISTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    REGISTRY_FILE.write_text(
        json.dumps(registry, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


REGISTRY = load_registry()

# =========================================================
# HELPERS
# =========================================================

def clean_text(text: str) -> str:
    return " ".join(text.split()).strip()


def extract_direct_text(tag: Tag) -> str:
    parts = []
    for node in tag.children:
        if isinstance(node, NavigableString):
            txt = clean_text(str(node))
            if txt:
                parts.append(txt)
    return " ".join(parts)


def extract_links(tag: Tag):
    links = []
    for a in tag.find_all("a", recursive=False):
        href = a.get("href")
        text = clean_text(a.get_text())
        if href:
            links.append({"href": href, "text": text})
    return links


def node_to_json(node: Tag):
    if not isinstance(node, Tag):
        return None

    children = []
    for child in node.children:
        if isinstance(child, Tag):
            cj = node_to_json(child)
            if cj:
                children.append(cj)

    return {
        "tag": node.name,
        "attrs": dict(node.attrs),
        "text": extract_direct_text(node),
        "links": extract_links(node),
        "children": children
    }


def html_to_structured_json(html: str):
    soup = BeautifulSoup(html, "lxml")
    root = soup.body or soup
    return node_to_json(root)


def flatten_nodes(node, path=""):
    rows = []
    if not node:
        return rows

    current_path = f"{path}/{node['tag']}"

    if node["text"] or node["links"]:
        rows.append({
            "path": current_path,
            "tag": node["tag"],
            "text": node["text"],
            "links": json.dumps(node["links"], ensure_ascii=False),
            "attrs": json.dumps(node["attrs"], ensure_ascii=False)
        })

    for child in node.get("children", []):
        rows.extend(flatten_nodes(child, current_path))

    return rows


def save_json(data, name):
    path = JSON_DIR / name
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )
    return path


def save_csv(rows, name):
    path = CSV_DIR / name

    if not rows:
        return path

    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    return path


def update_registry(html_name, json_path, csv_path, rows_count):
    REGISTRY[html_name] = {
        "source_file": str((HTML_DIR / html_name).as_posix()),
        "json_file": str(json_path.as_posix()),
        "csv_file": str(csv_path.as_posix()),
        "rows": rows_count,
        "last_updated": datetime.now().isoformat(timespec="seconds")
    }
    save_registry(REGISTRY)

# =========================================================
# INPUT UI
# =========================================================

st.subheader("📥 HTML Input")

html_files = sorted([p.name for p in HTML_DIR.glob("*.html")])

col1, col2, col3 = st.columns(3)

with col1:
    selected_file = st.selectbox(
        "📂 Select from data/html/",
        ["-- None --"] + html_files
    )

with col2:
    uploaded_file = st.file_uploader(
        "⬆️ Upload HTML file",
        type=["html", "htm"]
    )

with col3:
    st.caption("✏️ Paste raw HTML below")


html_text = st.text_area(
    "Raw HTML Input",
    height=200,
    placeholder="<html>...</html>"
)

# =========================================================
# RESOLVE SOURCE
# =========================================================

html_source = None
html_name = None
source_label = None

if selected_file != "-- None --":
    html_name = selected_file
    html_source = (HTML_DIR / selected_file).read_text(encoding="utf-8", errors="ignore")
    source_label = f"📂 data/html/{selected_file}"

elif uploaded_file:
    html_name = uploaded_file.name
    html_source = uploaded_file.read().decode("utf-8", errors="ignore")
    (HTML_DIR / html_name).write_text(html_source, encoding="utf-8")
    source_label = f"⬆️ Uploaded and saved: {html_name}"

elif html_text.strip():
    html_name = "manual_input.html"
    html_source = html_text
    source_label = "✏️ Raw text input"

if not html_source:
    st.info("⬆️ Select, upload, or paste HTML to begin.")
    st.stop()

st.success(f"Source: {source_label}")

# =========================================================
# PARSE
# =========================================================

with st.spinner("Parsing HTML..."):
    structured = html_to_structured_json(html_source)
    flat_rows = flatten_nodes(structured)

st.success(f"✅ Parsed {len(flat_rows)} structured blocks")

# =========================================================
# ACTION BAR
# =========================================================

st.divider()
colA, colB, colC = st.columns(3)

json_name = html_name.replace(".html", ".json")
csv_name = html_name.replace(".html", ".csv")

with colA:
    save_clicked = st.button("💾 Save JSON + CSV + Registry")

with colB:
    st.caption(f"JSON → {json_name}")
    st.caption(f"CSV → {csv_name}")

with colC:
    st.caption(f"Registry entries: {len(REGISTRY)}")

if save_clicked:
    json_path = save_json(structured, json_name)
    csv_path = save_csv(flat_rows, csv_name)
    update_registry(html_name, json_path, csv_path, len(flat_rows))
    st.success("✅ Saved JSON, CSV, and registry updated")

# =========================================================
# TABS
# =========================================================

tab1, tab2, tab3 = st.tabs(["🌳 Tree", "📋 Table", "📚 Registry"])

with tab1:
    st.json(structured, expanded=False)

with tab2:
    st.dataframe(flat_rows, use_container_width=True, height=520)

with tab3:
    st.subheader("📚 Registry Index")
    if REGISTRY:
        st.json(REGISTRY)
    else:
        st.info("Registry is empty.")


# import json
# from pathlib import Path
# import streamlit as st
# from bs4 import BeautifulSoup, NavigableString, Tag

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="🧩 HTML Structured Parser",
#     layout="wide"
# )

# st.title("🧩 HTML → Structured JSON Parser")
# st.caption("Safely extract text, links, attributes, and DOM hierarchy without concatenation")

# DATA_DIR = Path("data/html_parsed")
# DATA_DIR.mkdir(parents=True, exist_ok=True)

# HTML_DIR = Path("data/html")
# HTML_DIR.mkdir(parents=True, exist_ok=True)

# # =========================================================
# # HELPERS
# # =========================================================

# def clean_text(text: str) -> str:
#     return " ".join(text.split()).strip()


# def extract_direct_text(tag: Tag) -> str:
#     """
#     Extract only text directly under this tag (not from children).
#     Prevents concatenated garbage text.
#     """
#     parts = []

#     for node in tag.children:
#         if isinstance(node, NavigableString):
#             txt = clean_text(str(node))
#             if txt:
#                 parts.append(txt)

#     return " ".join(parts)


# def extract_links(tag: Tag):
#     links = []

#     for a in tag.find_all("a", recursive=False):
#         href = a.get("href")
#         text = clean_text(a.get_text())
#         if href:
#             links.append({
#                 "href": href,
#                 "text": text
#             })

#     return links


# def node_to_json(node: Tag):
#     if not isinstance(node, Tag):
#         return None

#     children = []
#     for child in node.children:
#         if isinstance(child, Tag):
#             cj = node_to_json(child)
#             if cj:
#                 children.append(cj)

#     return {
#         "tag": node.name,
#         "attrs": dict(node.attrs),
#         "text": extract_direct_text(node),
#         "links": extract_links(node),
#         "children": children
#     }


# def html_to_structured_json(html: str):
#     soup = BeautifulSoup(html, "lxml")
#     root = soup.body or soup
#     return node_to_json(root)


# def flatten_nodes(node, path=""):
#     rows = []

#     if not node:
#         return rows

#     current_path = f"{path}/{node['tag']}"

#     if node["text"] or node["links"]:
#         rows.append({
#             "path": current_path,
#             "tag": node["tag"],
#             "text": node["text"],
#             "links": node["links"],
#             "attrs": node["attrs"]
#         })

#     for child in node.get("children", []):
#         rows.extend(flatten_nodes(child, current_path))

#     return rows


# def load_html_from_disk(filename: str):
#     path = HTML_DIR / filename
#     if not path.exists():
#         return None
#     return path.read_text(encoding="utf-8", errors="ignore")


# def save_json(data, name="parsed_html.json"):
#     path = DATA_DIR / name
#     path.write_text(
#         json.dumps(data, indent=2, ensure_ascii=False),
#         encoding="utf-8"
#     )
#     return path


# # =========================================================
# # INPUT UI
# # =========================================================

# st.subheader("📥 HTML Input")

# html_files = sorted([p.name for p in HTML_DIR.glob("*.html")])

# col1, col2, col3 = st.columns(3)

# with col1:
#     selected_file = st.selectbox(
#         "📂 Select from data/html/",
#         ["-- None --"] + html_files
#     )

# with col2:
#     uploaded_file = st.file_uploader(
#         "⬆️ Upload HTML file",
#         type=["html", "htm"]
#     )

# with col3:
#     st.caption("✏️ Paste raw HTML below")


# html_text = st.text_area(
#     "Raw HTML Input",
#     height=220,
#     placeholder="<html>...</html>"
# )

# # =========================================================
# # RESOLVE HTML SOURCE (Priority Order)
# # =========================================================

# html_source = None
# source_label = None

# if selected_file != "-- None --":
#     html_source = load_html_from_disk(selected_file)
#     source_label = f"📂 data/html/{selected_file}"

# elif uploaded_file:
#     html_source = uploaded_file.read().decode("utf-8", errors="ignore")
#     source_label = f"⬆️ Uploaded file: {uploaded_file.name}"

# elif html_text.strip():
#     html_source = html_text
#     source_label = "✏️ Raw text input"

# if not html_source:
#     st.info("⬆️ Select a file, upload HTML, or paste raw HTML to begin.")
#     st.stop()

# st.success(f"Source: {source_label}")

# # =========================================================
# # PARSE
# # =========================================================

# with st.spinner("Parsing HTML..."):
#     structured = html_to_structured_json(html_source)
#     flat_rows = flatten_nodes(structured)

# st.success(f"✅ Parsed {len(flat_rows)} structured blocks")

# # =========================================================
# # TABS
# # =========================================================

# tab1, tab2, tab3 = st.tabs(["🌳 Tree View", "📋 Flat Table", "💾 Export"])


# # -----------------------
# # TREE VIEW
# # -----------------------

# with tab1:
#     st.subheader("🌳 DOM Tree (Structured JSON)")
#     st.json(structured, expanded=False)


# # -----------------------
# # FLAT TABLE
# # -----------------------

# with tab2:
#     st.subheader("📋 Flattened View")

#     search = st.text_input("🔍 Filter text / path / link")

#     rows = flat_rows

#     if search:
#         search_lower = search.lower()
#         rows = [
#             r for r in rows
#             if search_lower in json.dumps(r, ensure_ascii=False).lower()
#         ]

#     st.write(f"Showing {len(rows)} rows")
#     st.dataframe(rows, use_container_width=True, height=520)


# # -----------------------
# # EXPORT
# # -----------------------

# with tab3:
#     st.subheader("💾 Export Parsed JSON")

#     filename = st.text_input(
#         "Filename",
#         value="parsed_html.json"
#     )

#     col_a, col_b = st.columns(2)

#     with col_a:
#         if st.button("💾 Save JSON"):
#             path = save_json(structured, filename)
#             st.success(f"Saved to {path}")

#     with col_b:
#         st.download_button(
#             "⬇️ Download JSON",
#             data=json.dumps(structured, indent=2, ensure_ascii=False),
#             file_name=filename,
#             mime="application/json"
#         )

# import json
# from pathlib import Path
# import streamlit as st
# from bs4 import BeautifulSoup, NavigableString, Tag

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="🧩 HTML Structured Parser",
#     layout="wide"
# )

# st.title("🧩 HTML → Structured JSON Parser")
# st.caption("Safely extract text, links, attributes, and DOM hierarchy without concatenation")

# DATA_DIR = Path("data/html_parsed")
# DATA_DIR.mkdir(parents=True, exist_ok=True)

# # =========================================================
# # HELPERS
# # =========================================================

# def clean_text(text: str) -> str:
#     return " ".join(text.split()).strip()


# def extract_direct_text(tag: Tag) -> str:
#     """
#     Extract only text directly under this tag (not from children).
#     Prevents concatenated garbage text.
#     """
#     parts = []

#     for node in tag.children:
#         if isinstance(node, NavigableString):
#             txt = clean_text(str(node))
#             if txt:
#                 parts.append(txt)

#     return " ".join(parts)


# def extract_links(tag: Tag):
#     links = []

#     for a in tag.find_all("a", recursive=False):
#         href = a.get("href")
#         text = clean_text(a.get_text())
#         if href:
#             links.append({
#                 "href": href,
#                 "text": text
#             })

#     return links


# def node_to_json(node: Tag):
#     if not isinstance(node, Tag):
#         return None

#     return {
#         "tag": node.name,
#         "attrs": dict(node.attrs),
#         "text": extract_direct_text(node),
#         "links": extract_links(node),
#         "children": [
#             child_json
#             for child in (
#                 node_to_json(child)
#                 for child in node.children
#                 if isinstance(child, Tag)
#             )
#             if child_json is not None
#         ]
#     }


# def html_to_structured_json(html: str):
#     soup = BeautifulSoup(html, "lxml")
#     root = soup.body or soup
#     return node_to_json(root)


# def flatten_nodes(node, path=""):
#     rows = []

#     if not node:
#         return rows

#     current_path = f"{path}/{node['tag']}"

#     if node["text"] or node["links"]:
#         rows.append({
#             "path": current_path,
#             "tag": node["tag"],
#             "text": node["text"],
#             "links": node["links"],
#             "attrs": node["attrs"]
#         })

#     for child in node.get("children", []):
#         rows.extend(flatten_nodes(child, current_path))

#     return rows


# def save_json(data, name="parsed_html.json"):
#     path = DATA_DIR / name
#     path.write_text(
#         json.dumps(data, indent=2, ensure_ascii=False),
#         encoding="utf-8"
#     )
#     return path


# # =========================================================
# # UI
# # =========================================================

# st.subheader("📥 Input HTML")

# col1, col2 = st.columns(2)

# with col1:
#     uploaded_file = st.file_uploader(
#         "Upload HTML file",
#         type=["html", "htm"]
#     )

# with col2:
#     html_text = st.text_area(
#         "Or paste raw HTML",
#         height=220,
#         placeholder="<html>...</html>"
#     )


# html_source = None

# if uploaded_file:
#     html_source = uploaded_file.read().decode("utf-8", errors="ignore")

# elif html_text.strip():
#     html_source = html_text


# if not html_source:
#     st.info("⬆️ Upload an HTML file or paste HTML to begin.")
#     st.stop()


# # =========================================================
# # PARSE
# # =========================================================

# with st.spinner("Parsing HTML..."):
#     structured = html_to_structured_json(html_source)
#     flat_rows = flatten_nodes(structured)

# st.success(f"✅ Parsed {len(flat_rows)} structured blocks")

# # =========================================================
# # TABS
# # =========================================================

# tab1, tab2, tab3 = st.tabs(["🌳 Tree View", "📋 Flat Table", "💾 Export"])


# # -----------------------
# # TREE VIEW
# # -----------------------

# with tab1:
#     st.subheader("🌳 DOM Tree (Structured JSON)")
#     st.json(structured, expanded=False)


# # -----------------------
# # FLAT TABLE
# # -----------------------

# with tab2:
#     st.subheader("📋 Flattened View")

#     search = st.text_input("🔍 Filter text / path / link")

#     rows = flat_rows

#     if search:
#         search_lower = search.lower()
#         rows = [
#             r for r in rows
#             if search_lower in json.dumps(r, ensure_ascii=False).lower()
#         ]

#     st.write(f"Showing {len(rows)} rows")
#     st.dataframe(rows, use_container_width=True, height=500)


# # -----------------------
# # EXPORT
# # -----------------------

# with tab3:
#     st.subheader("💾 Export Parsed JSON")

#     filename = st.text_input(
#         "Filename",
#         value="parsed_html.json"
#     )

#     col_a, col_b = st.columns(2)

#     with col_a:
#         if st.button("💾 Save JSON"):
#             path = save_json(structured, filename)
#             st.success(f"Saved to {path}")

#     with col_b:
#         st.download_button(
#             "⬇️ Download JSON",
#             data=json.dumps(structured, indent=2, ensure_ascii=False),
#             file_name=filename,
#             mime="application/json"
#         )
```

## 📁 `pages/08_csv_to_markdown.py`

```python
import json
import pandas as pd
from pathlib import Path
from datetime import datetime
import streamlit as st

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="📄 CSV → Markdown Converter",
    layout="wide"
)

st.title("📄 CSV → Markdown Generator")
st.caption("Convert parsed CSV datasets into clean Markdown tables")

# =========================================================
# PATH CONFIG
# =========================================================

CSV_DIR = Path("data/html_parsed/csv")
MD_DIR = Path("data/html_parsed/markdown")
REGISTRY_FILE = Path("data/html_parsed/markdown_registry.json")

CSV_DIR.mkdir(parents=True, exist_ok=True)
MD_DIR.mkdir(parents=True, exist_ok=True)

# =========================================================
# REGISTRY
# =========================================================

def load_registry():
    if REGISTRY_FILE.exists():
        try:
            return json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def save_registry(registry):
    REGISTRY_FILE.write_text(
        json.dumps(registry, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


REGISTRY = load_registry()

# =========================================================
# UI — SELECT CSV
# =========================================================

st.subheader("📂 Select CSV Dataset")

csv_files = sorted([p.name for p in CSV_DIR.glob("*.csv")])

if not csv_files:
    st.warning("No CSV files found in data/html_parsed/csv/")
    st.stop()

selected_csv = st.selectbox(
    "Choose CSV file",
    csv_files
)

csv_path = CSV_DIR / selected_csv
df = pd.read_csv(csv_path)

st.success(f"Loaded {selected_csv} ({len(df)} rows)")

# =========================================================
# PREVIEW
# =========================================================

st.subheader("👀 Preview")

st.dataframe(df.head(200), use_container_width=True, height=350)

# =========================================================
# COLUMN SELECTION
# =========================================================

st.subheader("🧩 Column Selection")

columns = list(df.columns)
selected_columns = st.multiselect(
    "Select columns to include in Markdown",
    options=columns,
    default=columns
)

if not selected_columns:
    st.warning("Please select at least one column.")
    st.stop()

filtered_df = df[selected_columns]

# =========================================================
# FILTERING
# =========================================================

st.subheader("🔍 Optional Filter")

filter_text = st.text_input("Filter rows containing text")

if filter_text:
    mask = filtered_df.apply(
        lambda row: filter_text.lower() in row.astype(str).str.lower().to_string(),
        axis=1
    )
    filtered_df = filtered_df[mask]
    st.info(f"Filtered to {len(filtered_df)} rows")

# =========================================================
# MARKDOWN GENERATION
# =========================================================

def dataframe_to_markdown(df: pd.DataFrame) -> str:
    return df.to_markdown(index=False)


markdown_text = dataframe_to_markdown(filtered_df)

# =========================================================
# MARKDOWN PREVIEW
# =========================================================

st.subheader("📝 Markdown Preview")

st.code(markdown_text, language="markdown")

# =========================================================
# SAVE
# =========================================================

st.subheader("💾 Save Markdown")

default_name = selected_csv.replace(".csv", ".md")
md_name = st.text_input("Markdown filename", value=default_name)

colA, colB = st.columns(2)

with colA:
    save_clicked = st.button("💾 Save Markdown")

with colB:
    st.download_button(
        "⬇️ Download Markdown",
        markdown_text,
        file_name=md_name,
        mime="text/markdown"
    )

if save_clicked:
    md_path = MD_DIR / md_name
    md_path.write_text(markdown_text, encoding="utf-8")

    REGISTRY[md_name] = {
        "source_csv": str(csv_path),
        "markdown_file": str(md_path),
        "rows": len(filtered_df),
        "columns": selected_columns,
        "generated_at": datetime.now().isoformat(timespec="seconds")
    }
    save_registry(REGISTRY)

    st.success(f"✅ Saved {md_name} and updated registry")

# =========================================================
# REGISTRY VIEW
# =========================================================

st.divider()
st.subheader("📚 Markdown Registry")

if REGISTRY:
    st.json(REGISTRY)
else:
    st.info("Registry empty.")
```

## 📁 `pages/09_llm_to_html_matcher.py`

```python
import json
import csv
from io import StringIO
from pathlib import Path
import pandas as pd
import streamlit as st
from rapidfuzz import fuzz

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🔗 LLM → HTML Source Matcher",
    layout="wide"
)

st.title("🔗 Match LLM University Output to Parsed HTML CSV")
st.caption("Find which html_parsed CSV generated the LLM extraction")

# =========================================================
# PATH CONFIG
# =========================================================

HTML_CSV_DIR = Path("data/html_parsed/csv")
HTML_CSV_DIR.mkdir(parents=True, exist_ok=True)

# =========================================================
# INPUT — LLM CSV ROW
# =========================================================

st.subheader("📥 Paste LLM CSV Row")

raw_row = st.text_area(
    "Paste exactly one CSV row from the LLM output",
    height=150
)

def parse_llm_row(text):
    reader = csv.reader(StringIO(text))
    rows = list(reader)
    return rows[0] if rows else None


llm_row = None
if raw_row.strip():
    try:
        llm_row = parse_llm_row(raw_row)
    except Exception as e:
        st.error(f"CSV parsing failed: {e}")
        st.stop()

if not llm_row:
    st.info("Paste a CSV row to begin.")
    st.stop()

CSV_HEADER = [
    "name","country","region","majors","programs",
    "ranking","tuitionFee","description","image","webAddress"
]

llm = dict(zip(CSV_HEADER, llm_row))
st.success("LLM row parsed successfully")
st.json(llm)

university_name = llm.get("name", "")
homepage = llm.get("webAddress", "")
description = llm.get("description", "")

# =========================================================
# LOAD ALL HTML PARSED CSVs
# =========================================================

st.subheader("📂 Scanning Parsed HTML CSVs")

csv_files = sorted(HTML_CSV_DIR.glob("*.csv"))

if not csv_files:
    st.warning("No parsed HTML CSV files found.")
    st.stop()

matches = []

for csv_path in csv_files:
    try:
        df = pd.read_csv(csv_path)
    except Exception:
        continue

    for _, row in df.iterrows():
        text_blob = " ".join([
            str(row.get("text", "")),
            str(row.get("links", "")),
            str(row.get("attrs", "")),
        ])

        score_name = fuzz.partial_ratio(university_name.lower(), text_blob.lower())
        score_url = fuzz.partial_ratio(homepage.lower(), text_blob.lower()) if homepage else 0
        score_desc = fuzz.partial_ratio(description[:80].lower(), text_blob.lower())

        combined_score = max(score_name, score_url * 1.3, score_desc * 0.7)

        if combined_score > 65:
            matches.append({
                "file": csv_path.name,
                "path": row.get("path"),
                "text_snippet": text_blob[:180],
                "score_name": round(score_name, 1),
                "score_url": round(score_url, 1),
                "score_desc": round(score_desc, 1),
                "combined_score": round(combined_score, 1),
            })

matches = sorted(matches, key=lambda x: x["combined_score"], reverse=True)

st.success(f"Found {len(matches)} candidate matches")

# =========================================================
# DISPLAY MATCHES
# =========================================================

if matches:
    df_matches = pd.DataFrame(matches)
    st.dataframe(df_matches, use_container_width=True, height=450)

    best = matches[0]
    st.info(
        f"🏆 Best match: {best['file']} "
        f"(score={best['combined_score']})"
    )
else:
    st.warning("No strong matches found.")

# =========================================================
# OPTIONAL CONFIRMATION REGISTRY
# =========================================================

MATCH_REGISTRY = Path("data/html_parsed/llm_html_matches.json")

def load_match_registry():
    if MATCH_REGISTRY.exists():
        try:
            return json.loads(MATCH_REGISTRY.read_text())
        except Exception:
            pass
    return []


def save_match_registry(data):
    MATCH_REGISTRY.write_text(json.dumps(data, indent=2))


registry = load_match_registry()

st.subheader("✅ Confirm Match")

if matches:
    selected_match = st.selectbox(
        "Select confirmed match",
        matches,
        format_func=lambda m: f"{m['file']} | {m['path']} | score={m['combined_score']}"
    )

    if st.button("💾 Save Match"):
        registry.append({
            "university": university_name,
            "webAddress": homepage,
            "matched_file": selected_match["file"],
            "matched_path": selected_match["path"],
            "score": selected_match["combined_score"],
        })
        save_match_registry(registry)
        st.success("Match saved to registry")

st.subheader("📚 Match Registry")
st.json(registry)
```

## 📁 `pages/10_llm_to_html_matcher_v2.py`

```python
import json
import csv
import re
from io import StringIO
from pathlib import Path
from datetime import datetime

import pandas as pd
import streamlit as st
from rapidfuzz import fuzz

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🎓 Major Parser & HTML Linker",
    layout="wide"
)

st.title("🎓 Major Parser & HTML Linker")
st.caption("Parse majors from LLM CSV output, normalize them, and automatically match to parsed HTML sources")

# =========================================================
# PATH CONFIG
# =========================================================

HTML_CSV_DIR = Path("data/html_parsed/csv")
MAJOR_DIR = Path("data/majors")
REGISTRY_FILE = MAJOR_DIR / "registry.json"
MATCH_REGISTRY_FILE = MAJOR_DIR / "html_match_registry.json"

HTML_CSV_DIR.mkdir(parents=True, exist_ok=True)
MAJOR_DIR.mkdir(parents=True, exist_ok=True)

# =========================================================
# REGISTRY UTILITIES
# =========================================================

def load_json_safe(path, default):
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return default


def save_json_safe(path, data):
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


REGISTRY = load_json_safe(REGISTRY_FILE, [])
MATCH_REGISTRY = load_json_safe(MATCH_REGISTRY_FILE, [])

# =========================================================
# INPUT — LLM CSV ROW
# =========================================================

st.subheader("📥 Paste LLM CSV Row")

raw_csv_row = st.text_area(
    "Paste exactly ONE CSV row from LLM output",
    height=160,
    placeholder='"The University of British Columbia",Canada,North America,"[{...}]",Bachelor, Master,...'
)


def parse_llm_row(text):
    reader = csv.reader(StringIO(text))
    rows = list(reader)
    return rows[0] if rows else None


CSV_HEADER = [
    "name",
    "country",
    "region",
    "majors",
    "programs",
    "ranking",
    "tuitionFee",
    "description",
    "image",
    "webAddress",
]

llm_row = None
llm_data = None

if raw_csv_row.strip():
    try:
        llm_row = parse_llm_row(raw_csv_row)
        if not llm_row or len(llm_row) != 10:
            st.error(f"Expected exactly 10 columns, got {len(llm_row) if llm_row else 0}")
            st.stop()
        llm_data = dict(zip(CSV_HEADER, llm_row))
    except Exception as e:
        st.error(f"CSV parsing failed: {e}")
        st.stop()

if not llm_data:
    st.info("Paste a CSV row to begin.")
    st.stop()

st.success("✅ LLM row parsed successfully")
st.json(llm_data)

# =========================================================
# PARSE MAJORS JSON
# =========================================================

def parse_majors(raw):
    if not isinstance(raw, str) or not raw.strip():
        return []
    try:
        return json.loads(raw)
    except Exception as e:
        st.error(f"Failed to parse majors JSON: {e}")
        return []


majors = parse_majors(llm_data.get("majors", ""))

if not majors:
    st.warning("No majors found in LLM output.")
    st.stop()

st.success(f"🎯 Parsed {len(majors)} majors")

# =========================================================
# NORMALIZATION UTILITIES
# =========================================================

def extract_currency_numbers(text):
    """
    Extract numeric values from tuition text.
    Example:
    'Domestic: 5,626.02 | International: 9,883.98'
    """
    if not isinstance(text, str):
        return {"raw": "", "values": []}

    numbers = re.findall(r"[\d,.]+", text)
    values = []

    for n in numbers:
        try:
            values.append(float(n.replace(",", "")))
        except Exception:
            pass

    return {
        "raw": text,
        "values": values
    }


def normalize_requirements(reqs):
    normalized = []
    for r in reqs or []:
        normalized.append({
            "type": (r.get("type") or "").strip(),
            "value": (r.get("value") or "").strip(),
            "subItem": (r.get("subItem") or "").strip()
        })
    return normalized


def normalize_programs(programs):
    return sorted({p.strip() for p in (programs or []) if p.strip()})


# =========================================================
# ENRICH MAJORS
# =========================================================

enriched = []

for major in majors:
    tuition_info = extract_currency_numbers(major.get("majorTuitionFee", ""))

    enriched_major = {
        "university": llm_data.get("name"),
        "country": llm_data.get("country"),
        "region": llm_data.get("region"),
        "webAddress": llm_data.get("webAddress"),

        "majorName": major.get("majorName"),
        "majorCategory": major.get("majorCategory"),
        "majorUrl": major.get("majorUrl"),
        "majorDescription": major.get("majorDescription"),
        "majorPrograms": normalize_programs(major.get("majorPrograms")),
        "majorRanking": major.get("majorRanking"),

        "requirements": normalize_requirements(major.get("majorRequirements")),
        "tuition_raw": tuition_info.get("raw"),
        "tuition_values": tuition_info.get("values"),

        "parsed_at": datetime.now().isoformat(timespec="seconds")
    }

    enriched.append(enriched_major)

df_major = pd.DataFrame(enriched)

# =========================================================
# DISPLAY MAJORS
# =========================================================

st.subheader("📊 Enriched Major Table")
st.dataframe(df_major, use_container_width=True)

st.subheader("📋 Requirements Breakdown")

for idx, major in enumerate(enriched, start=1):
    with st.expander(f"{idx}. {major['majorName']}"):
        st.json(major["requirements"])

# =========================================================
# 🔍 AUTO MATCH TO PARSED HTML CSVs
# =========================================================

st.divider()
st.subheader("🔍 Auto-Match LLM Data to Parsed HTML Sources")

university_name = llm_data.get("name", "")
homepage = llm_data.get("webAddress", "")
description = llm_data.get("description", "")

matches = []
csv_files = sorted(HTML_CSV_DIR.glob("*.csv"))

if not csv_files:
    st.warning("No parsed HTML CSV files found for matching.")
else:
    with st.spinner("Scanning parsed HTML CSVs..."):
        for csv_path in csv_files:
            try:
                df = pd.read_csv(csv_path)
            except Exception:
                continue

            for _, row in df.iterrows():
                text_blob = " ".join([
                    str(row.get("text", "")),
                    str(row.get("links", "")),
                    str(row.get("attrs", "")),
                ]).lower()

                score_name = fuzz.partial_ratio(university_name.lower(), text_blob)
                score_url = fuzz.partial_ratio(homepage.lower(), text_blob) if homepage else 0
                score_desc = fuzz.partial_ratio(description[:120].lower(), text_blob)

                combined_score = max(
                    score_name,
                    score_url * 1.3,
                    score_desc * 0.7
                )

                if combined_score > 65:
                    matches.append({
                        "file": csv_path.name,
                        "path": row.get("path"),
                        "text_snippet": text_blob[:220],
                        "score_name": round(score_name, 1),
                        "score_url": round(score_url, 1),
                        "score_desc": round(score_desc, 1),
                        "combined_score": round(combined_score, 1),
                    })

matches = sorted(matches, key=lambda x: x["combined_score"], reverse=True)
st.success(f"Found {len(matches)} candidate matches")

# -----------------------------
# DISPLAY MATCHES
# -----------------------------

selected_match = None

if matches:
    df_matches = pd.DataFrame(matches)
    st.dataframe(df_matches, use_container_width=True, height=420)

    best_match = matches[0]
    st.info(
        f"🏆 Best match: {best_match['file']} "
        f"| path={best_match['path']} "
        f"| score={best_match['combined_score']}"
    )

    selected_match = st.selectbox(
        "Select confirmed match",
        matches,
        format_func=lambda m: f"{m['file']} | {m['path']} | score={m['combined_score']}"
    )

    if st.button("💾 Save HTML Match"):
        MATCH_REGISTRY.append({
            "university": university_name,
            "homepage": homepage,
            "matched_file": selected_match["file"],
            "matched_path": selected_match["path"],
            "score": selected_match["combined_score"],
            "confirmed_at": datetime.now().isoformat(timespec="seconds")
        })
        save_json_safe(MATCH_REGISTRY_FILE, MATCH_REGISTRY)
        st.success("✅ HTML match saved successfully")
else:
    st.warning("No strong matches found.")

st.subheader("📚 HTML Match Registry")
st.json(MATCH_REGISTRY)

# =========================================================
# 💾 SAVE ENRICHED MAJORS
# =========================================================

st.divider()
st.subheader("💾 Persist Enriched Majors")

slug = llm_data["name"].lower().replace(" ", "_").replace(",", "")
json_name = f"{slug}_majors.json"
csv_name = f"{slug}_majors.csv"

colA, colB = st.columns(2)

with colA:
    if st.button("💾 Save JSON + CSV"):
        json_path = MAJOR_DIR / json_name
        csv_path = MAJOR_DIR / csv_name

        json_path.write_text(
            json.dumps(enriched, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )
        df_major.to_csv(csv_path, index=False)

        REGISTRY.append({
            "university": llm_data["name"],
            "json_file": str(json_path),
            "csv_file": str(csv_path),
            "majors_count": len(enriched),
            "linked_html_csv": selected_match["file"] if selected_match else None,
            "generated_at": datetime.now().isoformat(timespec="seconds")
        })
        save_json_safe(REGISTRY_FILE, REGISTRY)

        st.success("✅ Majors saved and registry updated")

with colB:
    st.download_button(
        "⬇️ Download JSON",
        data=json.dumps(enriched, indent=2, ensure_ascii=False),
        file_name=json_name,
        mime="application/json"
    )

# =========================================================
# 📚 REGISTRY VIEW
# =========================================================

st.divider()
st.subheader("📚 Major Registry")
st.json(REGISTRY)


# import json
# import csv
# import re
# from io import StringIO
# from pathlib import Path
# from datetime import datetime
# import pandas as pd
# import streamlit as st

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="🎓 Major Parser & HTML Linker",
#     layout="wide"
# )

# st.title("🎓 Major Parser & HTML Linker")
# st.caption("Parse majors from LLM CSV output and optionally link to parsed HTML CSV")

# # =========================================================
# # PATH CONFIG
# # =========================================================

# HTML_CSV_DIR = Path("data/html_parsed/csv")
# MAJOR_DIR = Path("data/majors")
# REGISTRY_FILE = MAJOR_DIR / "registry.json"

# MAJOR_DIR.mkdir(parents=True, exist_ok=True)
# HTML_CSV_DIR.mkdir(parents=True, exist_ok=True)

# # =========================================================
# # REGISTRY
# # =========================================================

# def load_registry():
#     if REGISTRY_FILE.exists():
#         try:
#             return json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))
#         except Exception:
#             pass
#     return []


# def save_registry(registry):
#     REGISTRY_FILE.write_text(
#         json.dumps(registry, indent=2, ensure_ascii=False),
#         encoding="utf-8"
#     )


# REGISTRY = load_registry()

# # =========================================================
# # INPUT — LLM CSV ROW
# # =========================================================

# st.subheader("📥 Paste LLM CSV Row")

# raw_csv_row = st.text_area(
#     "Paste exactly ONE CSV row from LLM output",
#     height=160,
#     placeholder='"The University of British Columbia",Canada,North America,"[{...}]",Bachelor, Master,...'
# )

# def parse_llm_row(text):
#     reader = csv.reader(StringIO(text))
#     rows = list(reader)
#     if not rows:
#         return None
#     return rows[0]


# llm_row = None
# llm_data = None

# CSV_HEADER = [
#     "name",
#     "country",
#     "region",
#     "majors",
#     "programs",
#     "ranking",
#     "tuitionFee",
#     "description",
#     "image",
#     "webAddress",
# ]

# if raw_csv_row.strip():
#     try:
#         llm_row = parse_llm_row(raw_csv_row)
#         if len(llm_row) != 10:
#             st.error(f"Expected 10 columns, got {len(llm_row)}")
#             st.stop()
#         llm_data = dict(zip(CSV_HEADER, llm_row))
#     except Exception as e:
#         st.error(f"CSV parsing failed: {e}")
#         st.stop()

# if not llm_data:
#     st.info("Paste a CSV row to begin.")
#     st.stop()

# st.success("✅ LLM row parsed successfully")
# st.json(llm_data)

# # =========================================================
# # PARSE MAJORS JSON
# # =========================================================

# def parse_majors(raw):
#     if not isinstance(raw, str) or not raw.strip():
#         return []
#     try:
#         return json.loads(raw)
#     except Exception as e:
#         st.error(f"Failed to parse majors JSON: {e}")
#         return []


# majors = parse_majors(llm_data.get("majors", ""))

# if not majors:
#     st.warning("No majors found in LLM output.")
#     st.stop()

# st.success(f"🎯 Parsed {len(majors)} majors")

# # =========================================================
# # NORMALIZATION UTILITIES
# # =========================================================

# def extract_currency_numbers(text):
#     """
#     Extract numeric values from tuition text.
#     Example:
#     'Domestic: 5,626.02 | International: 9,883.98'
#     """
#     if not isinstance(text, str):
#         return {"raw": "", "values": []}

#     numbers = re.findall(r"[\d,.]+", text)
#     values = []

#     for n in numbers:
#         try:
#             values.append(float(n.replace(",", "")))
#         except Exception:
#             pass

#     return {
#         "raw": text,
#         "values": values
#     }


# def normalize_requirements(reqs):
#     normalized = []
#     for r in reqs or []:
#         normalized.append({
#             "type": (r.get("type") or "").strip(),
#             "value": (r.get("value") or "").strip(),
#             "subItem": (r.get("subItem") or "").strip()
#         })
#     return normalized


# def normalize_programs(programs):
#     return sorted({p.strip() for p in (programs or []) if p.strip()})


# # =========================================================
# # ENRICH MAJORS
# # =========================================================

# enriched = []

# for major in majors:
#     tuition_info = extract_currency_numbers(major.get("majorTuitionFee", ""))

#     enriched_major = {
#         "university": llm_data.get("name"),
#         "country": llm_data.get("country"),
#         "region": llm_data.get("region"),
#         "webAddress": llm_data.get("webAddress"),

#         "majorName": major.get("majorName"),
#         "majorCategory": major.get("majorCategory"),
#         "majorUrl": major.get("majorUrl"),
#         "majorDescription": major.get("majorDescription"),
#         "majorPrograms": normalize_programs(major.get("majorPrograms")),
#         "majorRanking": major.get("majorRanking"),

#         "requirements": normalize_requirements(major.get("majorRequirements")),
#         "tuition_raw": tuition_info.get("raw"),
#         "tuition_values": tuition_info.get("values"),

#         "parsed_at": datetime.now().isoformat(timespec="seconds")
#     }

#     enriched.append(enriched_major)

# df_major = pd.DataFrame(enriched)

# # =========================================================
# # DISPLAY
# # =========================================================

# st.subheader("📊 Enriched Major Table")
# st.dataframe(df_major, use_container_width=True)

# st.subheader("📋 Requirements Breakdown")

# for idx, major in enumerate(enriched, start=1):
#     with st.expander(f"{idx}. {major['majorName']}"):
#         st.json(major["requirements"])

# # =========================================================
# # OPTIONAL — LINK TO PARSED HTML CSV
# # =========================================================

# st.divider()
# st.subheader("🔗 Inspect Parsed HTML Source (Optional)")

# html_csv_files = sorted([p.name for p in HTML_CSV_DIR.glob("*.csv")])

# if html_csv_files:
#     selected_html_csv = st.selectbox(
#         "Select parsed HTML CSV",
#         ["-- None --"] + html_csv_files
#     )

#     if selected_html_csv != "-- None --":
#         html_df = pd.read_csv(HTML_CSV_DIR / selected_html_csv)
#         st.caption(f"Preview: {selected_html_csv}")
#         st.dataframe(html_df.head(300), use_container_width=True, height=400)
# else:
#     st.info("No HTML parsed CSV files found in data/html_parsed/csv")

# # =========================================================
# # SAVE
# # =========================================================

# st.divider()
# st.subheader("💾 Persist Majors")

# slug = llm_data["name"].lower().replace(" ", "_").replace(",", "")
# json_name = f"{slug}_majors.json"
# csv_name = f"{slug}_majors.csv"

# colA, colB = st.columns(2)

# with colA:
#     if st.button("💾 Save JSON + CSV"):
#         json_path = MAJOR_DIR / json_name
#         csv_path = MAJOR_DIR / csv_name

#         json_path.write_text(
#             json.dumps(enriched, indent=2, ensure_ascii=False),
#             encoding="utf-8"
#         )
#         df_major.to_csv(csv_path, index=False)

#         REGISTRY.append({
#             "university": llm_data["name"],
#             "json_file": str(json_path),
#             "csv_file": str(csv_path),
#             "majors_count": len(enriched),
#             "linked_html_csv": selected_html_csv if html_csv_files else None,
#             "generated_at": datetime.now().isoformat(timespec="seconds")
#         })
#         save_registry(REGISTRY)

#         st.success("✅ Majors saved and registry updated")

# with colB:
#     st.download_button(
#         "⬇️ Download JSON",
#         data=json.dumps(enriched, indent=2, ensure_ascii=False),
#         file_name=json_name,
#         mime="application/json"
#     )

# # =========================================================
# # REGISTRY VIEW
# # =========================================================

# st.divider()
# st.subheader("📚 Major Registry")
# st.json(REGISTRY)


# import json
# import re
# from pathlib import Path
# from datetime import datetime
# import pandas as pd
# import streamlit as st

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="🎓 Major Parser & Normalizer",
#     layout="wide"
# )

# st.title("🎓 University Major Parser & Normalizer")
# st.caption("Parse, normalize, validate, and persist structured majors")

# # =========================================================
# # PATH CONFIG
# # =========================================================

# DATASET_DIR = Path("data/university_dataset")
# MAJOR_DIR = DATASET_DIR / "majors"
# REGISTRY_FILE = MAJOR_DIR / "registry.json"

# MAJOR_DIR.mkdir(parents=True, exist_ok=True)

# # =========================================================
# # REGISTRY
# # =========================================================

# def load_registry():
#     if REGISTRY_FILE.exists():
#         try:
#             return json.loads(REGISTRY_FILE.read_text(encoding="utf-8"))
#         except Exception:
#             pass
#     return {}


# def save_registry(registry):
#     REGISTRY_FILE.write_text(
#         json.dumps(registry, indent=2, ensure_ascii=False),
#         encoding="utf-8"
#     )


# REGISTRY = load_registry()

# # =========================================================
# # LOAD UNIVERSITY DATASET
# # =========================================================

# DATASET_FILE = DATASET_DIR / "universities.csv"

# if not DATASET_FILE.exists():
#     st.error("universities.csv not found. Please ingest LLM data first.")
#     st.stop()

# df_univ = pd.read_csv(DATASET_FILE)

# if df_univ.empty:
#     st.warning("University dataset is empty.")
#     st.stop()

# # =========================================================
# # SELECT UNIVERSITY
# # =========================================================

# st.subheader("🏫 Select University")

# selected_name = st.selectbox(
#     "University",
#     sorted(df_univ["name"].dropna().unique())
# )

# row = df_univ[df_univ["name"] == selected_name].iloc[0]
# st.json(row.to_dict())

# # =========================================================
# # PARSE MAJORS JSON
# # =========================================================

# def parse_majors(raw):
#     if not isinstance(raw, str) or not raw.strip():
#         return []
#     try:
#         return json.loads(raw)
#     except Exception as e:
#         st.error(f"Failed to parse majors JSON: {e}")
#         return []


# majors = parse_majors(row.get("majors", ""))

# if not majors:
#     st.warning("No majors found for this university.")
#     st.stop()

# st.success(f"Parsed {len(majors)} majors")

# # =========================================================
# # NORMALIZATION UTILITIES
# # =========================================================

# def extract_currency_numbers(text):
#     """
#     Extract numeric tuition values from strings like:
#     'Domestic: 5,626.02 | International: 9,883.98'
#     """
#     if not isinstance(text, str):
#         return {}

#     numbers = re.findall(r"[\d,.]+", text)
#     values = [float(n.replace(",", "")) for n in numbers if n.replace(",", "").replace(".", "").isdigit()]

#     return {
#         "raw": text,
#         "values": values
#     }


# def normalize_requirements(reqs):
#     normalized = []
#     for r in reqs or []:
#         normalized.append({
#             "type": r.get("type", "").strip(),
#             "value": r.get("value", "").strip(),
#             "subItem": r.get("subItem", "").strip()
#         })
#     return normalized


# def normalize_programs(programs):
#     return sorted({p.strip() for p in programs or [] if p.strip()})


# # =========================================================
# # ENRICH MAJORS
# # =========================================================

# enriched = []

# for major in majors:
#     tuition_info = extract_currency_numbers(major.get("majorTuitionFee", ""))

#     enriched_major = {
#         "university": selected_name,
#         "majorName": major.get("majorName"),
#         "majorCategory": major.get("majorCategory"),
#         "majorUrl": major.get("majorUrl"),
#         "majorDescription": major.get("majorDescription"),
#         "majorPrograms": normalize_programs(major.get("majorPrograms")),
#         "requirements": normalize_requirements(major.get("majorRequirements")),
#         "tuition_raw": tuition_info.get("raw"),
#         "tuition_values": tuition_info.get("values"),
#         "majorRanking": major.get("majorRanking"),
#         "parsed_at": datetime.now().isoformat(timespec="seconds")
#     }

#     enriched.append(enriched_major)

# df_major = pd.DataFrame(enriched)

# # =========================================================
# # DISPLAY
# # =========================================================

# st.subheader("📊 Enriched Major Table")
# st.dataframe(df_major, use_container_width=True)

# # =========================================================
# # REQUIREMENTS VIEW
# # =========================================================

# st.subheader("📋 Requirements Breakdown")

# for idx, major in enumerate(enriched, start=1):
#     with st.expander(f"{idx}. {major['majorName']}"):
#         st.json(major["requirements"])

# # =========================================================
# # SAVE
# # =========================================================

# st.subheader("💾 Persist Majors")

# slug = selected_name.lower().replace(" ", "_").replace(",", "")
# json_name = f"{slug}_majors.json"
# csv_name = f"{slug}_majors.csv"

# colA, colB = st.columns(2)

# with colA:
#     if st.button("💾 Save JSON + CSV"):
#         json_path = MAJOR_DIR / json_name
#         csv_path = MAJOR_DIR / csv_name

#         json_path.write_text(json.dumps(enriched, indent=2, ensure_ascii=False), encoding="utf-8")
#         df_major.to_csv(csv_path, index=False)

#         REGISTRY[json_name] = {
#             "university": selected_name,
#             "json_file": str(json_path),
#             "csv_file": str(csv_path),
#             "majors_count": len(enriched),
#             "generated_at": datetime.now().isoformat(timespec="seconds")
#         }
#         save_registry(REGISTRY)

#         st.success("✅ Majors saved and registry updated")

# with colB:
#     st.download_button(
#         "⬇️ Download JSON",
#         data=json.dumps(enriched, indent=2, ensure_ascii=False),
#         file_name=json_name,
#         mime="application/json"
#     )

# # =========================================================
# # REGISTRY VIEW
# # =========================================================

# st.divider()
# st.subheader("📚 Major Registry")
# st.json(REGISTRY)
```

## 📁 `pages/11_html_structure_discovery.py`

```python
import json
import csv
from pathlib import Path
from collections import defaultdict
from difflib import SequenceMatcher

import pandas as pd
import streamlit as st

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🧭 HTML Structure Discovery Engine",
    layout="wide"
)

st.title("🧭 HTML Structure Discovery Engine")
st.caption("Automatically discover DOM paths that contain structured data")

# =========================================================
# PATH CONFIG
# =========================================================

HTML_CSV_DIR = Path("data/html_parsed/csv")
HTML_CSV_DIR.mkdir(parents=True, exist_ok=True)

# =========================================================
# INPUT — LLM CSV ROW
# =========================================================

st.subheader("📥 Paste LLM CSV Row")

raw_csv_row = st.text_area(
    "Paste one CSV row from LLM output",
    height=140
)

def parse_llm_row(text):
    reader = csv.reader([text])
    rows = list(reader)
    return rows[0] if rows else None


llm_row = None
llm_data = None

CSV_HEADER = [
    "name","country","region","majors","programs",
    "ranking","tuitionFee","description","image","webAddress"
]

if raw_csv_row.strip():
    try:
        llm_row = parse_llm_row(raw_csv_row)
        llm_data = dict(zip(CSV_HEADER, llm_row))
    except Exception as e:
        st.error(f"CSV parse error: {e}")
        st.stop()

if not llm_data:
    st.info("Paste a CSV row to begin.")
    st.stop()

st.success("LLM row parsed")
st.json(llm_data)

# =========================================================
# SELECT MATCHED HTML CSV
# =========================================================

st.subheader("📂 Select Matched HTML CSV")

csv_files = sorted([p.name for p in HTML_CSV_DIR.glob("*.csv")])

if not csv_files:
    st.warning("No parsed HTML CSV files found.")
    st.stop()

selected_csv = st.selectbox(
    "Choose HTML CSV file",
    csv_files
)

df = pd.read_csv(HTML_CSV_DIR / selected_csv)

st.caption(f"Loaded {selected_csv} ({len(df)} rows)")
st.dataframe(df.head(200), use_container_width=True)

# =========================================================
# SIMILARITY ENGINE
# =========================================================

def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def row_blob(row):
    return " ".join([
        str(row.get("text", "")),
        str(row.get("links", "")),
        str(row.get("attrs", "")),
    ])


TARGETS = {
    "university_name": llm_data.get("name", ""),
    "homepage": llm_data.get("webAddress", ""),
    "description": llm_data.get("description", ""),
}

try:
    majors = json.loads(llm_data.get("majors", "[]"))
    if majors:
        TARGETS["major_url"] = majors[0].get("majorUrl", "")
        TARGETS["major_name"] = majors[0].get("majorName", "")
except Exception:
    pass

# =========================================================
# SCAN HTML ROWS
# =========================================================

st.subheader("🔍 Scanning DOM Rows")

matches = defaultdict(list)

for _, row in df.iterrows():
    blob = row_blob(row)
    path = row.get("path")

    for key, target in TARGETS.items():
        if not target:
            continue

        score = similarity(target, blob)

        if score > 0.45:
            matches[key].append({
                "path": path,
                "text": blob[:180],
                "score": round(score, 3)
            })

# =========================================================
# AGGREGATE BEST PATHS
# =========================================================

def aggregate_paths(rows):
    counter = defaultdict(list)
    for r in rows:
        counter[r["path"]].append(r["score"])

    ranked = [
        {
            "path": path,
            "mean_score": round(sum(scores) / len(scores), 3),
            "hits": len(scores)
        }
        for path, scores in counter.items()
    ]

    return sorted(ranked, key=lambda x: (x["mean_score"], x["hits"]), reverse=True)


selectors = {}

st.subheader("🏆 Best Structural Matches")

for field, rows in matches.items():
    if not rows:
        continue

    ranked = aggregate_paths(rows)
    best = ranked[0]

    selectors[field] = {
        "path": best["path"],
        "confidence": best["mean_score"],
        "hits": best["hits"]
    }

    with st.expander(f"{field} → {best['path']}"):
        st.write("Best candidate:")
        st.json(best)
        st.write("Top matches:")
        st.dataframe(pd.DataFrame(ranked[:10]))

# =========================================================
# EXPORT PARSER BLUEPRINT
# =========================================================

st.subheader("💾 Export Parser Blueprint")

blueprint = {
    "source_csv": selected_csv,
    "generated_at": pd.Timestamp.now().isoformat(),
    "targets": TARGETS,
    "selectors": selectors
}

st.json(blueprint)

blueprint_path = Path("data/parser_blueprints")
blueprint_path.mkdir(parents=True, exist_ok=True)

filename = st.text_input(
    "Blueprint filename",
    value=selected_csv.replace(".csv", "_parser.json")
)

if st.button("💾 Save Blueprint"):
    path = blueprint_path / filename
    path.write_text(json.dumps(blueprint, indent=2), encoding="utf-8")
    st.success(f"Saved to {path}")
```

## 📁 `pages/12_html_row_selector.py`

```python
import json
from pathlib import Path
import pandas as pd
import streamlit as st

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="🧩 HTML Row Selector",
    layout="wide"
)

st.title("🧩 HTML Parsed CSV Row Selector")
st.caption("Select clean text, links, and attributes from parsed HTML CSVs")

HTML_CSV_DIR = Path("data/html_parsed/csv")
EXPORT_DIR = Path("data/html_parsed/selected")
EXPORT_DIR.mkdir(parents=True, exist_ok=True)

# =========================================================
# UTILITIES
# =========================================================

def safe_json_load(value):
    if pd.isna(value) or not str(value).strip():
        return None
    try:
        return json.loads(value)
    except Exception:
        return value


@st.cache_data
def load_csv(path: Path):
    df = pd.read_csv(path)
    df["links_parsed"] = df["links"].apply(safe_json_load)
    df["attrs_parsed"] = df["attrs"].apply(safe_json_load)
    df["row_id"] = df.index
    return df


# =========================================================
# CSV SELECTION
# =========================================================

csv_files = sorted(HTML_CSV_DIR.glob("*.csv"))

if not csv_files:
    st.error("No parsed HTML CSV files found.")
    st.stop()

selected_csv = st.selectbox(
    "📂 Select parsed HTML CSV",
    csv_files,
    format_func=lambda p: p.name
)

df = load_csv(selected_csv)

st.success(f"Loaded {len(df)} rows from {selected_csv.name}")

# =========================================================
# FILTER CONTROLS
# =========================================================

st.subheader("🔎 Filters")

c1, c2, c3 = st.columns(3)

with c1:
    tag_filter = st.multiselect(
        "Tag",
        sorted(df["tag"].dropna().unique().tolist())
    )

with c2:
    text_query = st.text_input("Text contains")

with c3:
    path_query = st.text_input("Path contains")

filtered = df.copy()

if tag_filter:
    filtered = filtered[filtered["tag"].isin(tag_filter)]

if text_query:
    filtered = filtered[
        filtered["text"].fillna("").str.contains(text_query, case=False)
    ]

if path_query:
    filtered = filtered[
        filtered["path"].fillna("").str.contains(path_query, case=False)
    ]

st.info(f"Showing {len(filtered)} filtered rows")

# =========================================================
# ROW SELECTION TABLE
# =========================================================

st.subheader("📋 Select Rows")

selection = st.data_editor(
    filtered[[
        "row_id",
        "path",
        "tag",
        "text",
        "links",
        "attrs",
    ]],
    use_container_width=True,
    height=520,
    num_rows="dynamic",
    key="row_editor",
    column_config={
        "row_id": st.column_config.NumberColumn("Row ID", disabled=True)
    }
)

selected_ids = selection["row_id"].tolist()
selected_rows = df[df["row_id"].isin(selected_ids)]

st.success(f"Selected {len(selected_rows)} rows")

# =========================================================
# PREVIEW SELECTED CONTENT
# =========================================================

st.subheader("👀 Selected Preview")

for _, row in selected_rows.iterrows():
    with st.expander(f"{row['tag']} | {row['path']}"):
        st.write("**Text:**")
        st.write(row["text"])

        st.write("**Links:**")
        st.json(row["links_parsed"])

        st.write("**Attributes:**")
        st.json(row["attrs_parsed"])

# =========================================================
# STRUCTURED EXPORT BUILDER
# =========================================================

st.subheader("📦 Build Structured Extraction")

structured = []

for _, row in selected_rows.iterrows():
    structured.append({
        "path": row["path"],
        "tag": row["tag"],
        "text": row["text"],
        "links": row["links_parsed"],
        "attrs": row["attrs_parsed"],
    })

st.json(structured)

# =========================================================
# EXPORT ACTIONS
# =========================================================

st.subheader("💾 Export")

export_name = st.text_input(
    "Export filename (without extension)",
    value=selected_csv.stem
)

c1, c2 = st.columns(2)

with c1:
    if st.button("⬇️ Export JSON"):
        out_path = EXPORT_DIR / f"{export_name}.json"
        out_path.write_text(
            json.dumps(structured, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )
        st.success(f"Saved → {out_path}")

with c2:
    if st.button("⬇️ Export CSV"):
        out_path = EXPORT_DIR / f"{export_name}.csv"
        pd.DataFrame(structured).to_csv(out_path, index=False)
        st.success(f"Saved → {out_path}")
```

## 📁 `pages/13_data.py`

```python
import streamlit as st
from pathlib import Path
import json
from datetime import datetime
from bs4 import BeautifulSoup

# =========================================================
# ABSOLUTE PATH CONFIG
# =========================================================

BASE_DIR = Path(__file__).resolve().parents[1].absolute()
DATA_DIR = (BASE_DIR / "data").absolute()

HTML_DIR = (DATA_DIR / "html").absolute()
PARSER_DIR = (DATA_DIR / "parsers").absolute()
SELECTOR_DIR = (DATA_DIR / "selectors").absolute()
OUTPUT_DIR = (DATA_DIR / "outputs").absolute()
REGISTRY_DIR = (DATA_DIR / "registry").absolute()

HTML_REGISTRY = (REGISTRY_DIR / "html_registry.json").absolute()
PARSER_REGISTRY = (REGISTRY_DIR / "parser_registry.json").absolute()
SELECTOR_REGISTRY = (REGISTRY_DIR / "selector_registry.json").absolute()
OUTPUT_REGISTRY = (REGISTRY_DIR / "output_registry.json").absolute()

for d in [HTML_DIR, PARSER_DIR, SELECTOR_DIR, OUTPUT_DIR, REGISTRY_DIR]:
    d.mkdir(parents=True, exist_ok=True)

for f in [HTML_REGISTRY, PARSER_REGISTRY, SELECTOR_REGISTRY, OUTPUT_REGISTRY]:
    if not f.exists():
        f.write_text("[]", encoding="utf-8")

# =========================================================
# SAFETY
# =========================================================

def safe_text(value):
    return value if isinstance(value, str) else ""

# =========================================================
# REGISTRY CORE
# =========================================================

def load_registry(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []


def save_registry(path: Path, data):
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


def next_id(prefix: str, registry: list):
    ids = [r.get("id") for r in registry if r.get("id")]
    if not ids:
        return f"{prefix}_0001"
    num = max(int(i.split("_")[1]) for i in ids) + 1
    return f"{prefix}_{num:04d}"


def resolve_path_safe(record: dict, base_dir: Path):
    try:
        if record.get("path"):
            return Path(record["path"])
        if record.get("file"):
            return (base_dir / record["file"]).absolute()
    except Exception:
        pass
    return None

# =========================================================
# STORAGE FUNCTIONS
# =========================================================

def store_html(html: str):
    registry = load_registry(HTML_REGISTRY)
    html_id = next_id("html", registry)

    filename = f"{html_id}.html"
    path = (HTML_DIR / filename).absolute()
    path.write_text(html, encoding="utf-8")

    entry = {
        "id": html_id,
        "file": filename,
        "path": str(path),
        "timestamp": datetime.utcnow().isoformat()
    }

    registry.append(entry)
    save_registry(HTML_REGISTRY, registry)
    return entry


def store_parser(code: str):
    registry = load_registry(PARSER_REGISTRY)
    parser_id = next_id("parser", registry)

    filename = f"{parser_id}.py"
    path = (PARSER_DIR / filename).absolute()
    path.write_text(code, encoding="utf-8")

    entry = {
        "id": parser_id,
        "file": filename,
        "path": str(path),
        "timestamp": datetime.utcnow().isoformat()
    }

    registry.append(entry)
    save_registry(PARSER_REGISTRY, registry)
    return entry


def store_selector(selector_json: dict, html_id: str):
    registry = load_registry(SELECTOR_REGISTRY)
    selector_id = next_id("selector", registry)

    filename = f"{selector_id}.json"
    path = (SELECTOR_DIR / filename).absolute()
    path.write_text(
        json.dumps(selector_json, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    entry = {
        "id": selector_id,
        "file": filename,
        "path": str(path),
        "html_id": html_id,
        "timestamp": datetime.utcnow().isoformat()
    }

    registry.append(entry)
    save_registry(SELECTOR_REGISTRY, registry)
    return entry


def store_output(result, html_id, parser_id, selector_id=None):
    registry = load_registry(OUTPUT_REGISTRY)
    output_id = next_id("output", registry)

    filename = f"{output_id}.json"
    path = (OUTPUT_DIR / filename).absolute()

    path.write_text(
        json.dumps(result, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    entry = {
        "id": output_id,
        "file": filename,
        "path": str(path),
        "html_id": html_id,
        "parser_id": parser_id,
        "selector_id": selector_id,
        "rows": len(result) if isinstance(result, list) else 1,
        "timestamp": datetime.utcnow().isoformat()
    }

    registry.append(entry)
    save_registry(OUTPUT_REGISTRY, registry)
    return entry

# =========================================================
# EXECUTION ENGINE
# =========================================================

def run_parser(code: str, html: str):
    namespace = {}
    exec(code, namespace)
    if "parse" not in namespace:
        raise RuntimeError("Parser must define parse(html)")
    return namespace["parse"](html)

# =========================================================
# SESSION STATE
# =========================================================

defaults = {
    "html": "",
    "parser_code": "",
    "selector_json": "",
    "html_meta": None,
    "parser_meta": None,
    "selector_meta": None,
}

for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# =========================================================
# UI
# =========================================================

st.set_page_config(page_title="🧬 Selector Parser Workspace", layout="wide")
st.title("🧬 Selector Parser Workspace")
st.caption("HTML • Selector • Parser • Output — fully versioned")

col_html, col_selector, col_py, col_exec = st.columns([1, 1, 1, 1])

# =========================================================
# HTML PANEL
# =========================================================

with col_html:
    st.subheader("📄 HTML")

    html_registry = load_registry(HTML_REGISTRY)
    html_records = []

    for r in html_registry:
        path = resolve_path_safe(r, HTML_DIR)
        if path and path.exists():
            r["_resolved_path"] = path
            html_records.append(r)

    html_ids = [""] + [r["id"] for r in html_records]
    selected_html = st.selectbox("Load existing HTML", html_ids)

    if selected_html:
        record = next(r for r in html_records if r["id"] == selected_html)
        st.session_state.html = record["_resolved_path"].read_text(encoding="utf-8")
        st.session_state.html_meta = record

    uploaded_html = st.file_uploader("Upload HTML", type=["html", "htm"])
    if uploaded_html:
        st.session_state.html = uploaded_html.read().decode("utf-8", errors="ignore")
        st.session_state.html_meta = None

    st.session_state.html = st.text_area("HTML Editor", safe_text(st.session_state.html), height=260)

# =========================================================
# SELECTOR PANEL
# =========================================================

with col_selector:
    st.subheader("🧭 Selector JSON")

    selector_registry = load_registry(SELECTOR_REGISTRY)
    selector_records = []

    for r in selector_registry:
        path = resolve_path_safe(r, SELECTOR_DIR)
        if path and path.exists():
            r["_resolved_path"] = path
            selector_records.append(r)

    selector_ids = [""] + [
        f"{r['id']} (html={r.get('html_id','')})" for r in selector_records
    ]

    selected_selector = st.selectbox("Load existing Selector", selector_ids)

    if selected_selector:
        sid = selected_selector.split(" ")[0]
        record = next(r for r in selector_records if r["id"] == sid)
        st.session_state.selector_json = record["_resolved_path"].read_text(encoding="utf-8")
        st.session_state.selector_meta = record

    uploaded_selector = st.file_uploader("Upload Selector JSON", type=["json"])
    if uploaded_selector:
        st.session_state.selector_json = uploaded_selector.read().decode("utf-8")
        st.session_state.selector_meta = None

    st.session_state.selector_json = st.text_area(
        "Selector JSON Editor",
        safe_text(st.session_state.selector_json),
        height=260
    )

# =========================================================
# PARSER PANEL
# =========================================================

with col_py:
    st.subheader("🐍 Python Parser")

    parser_registry = load_registry(PARSER_REGISTRY)
    parser_records = []

    for r in parser_registry:
        path = resolve_path_safe(r, PARSER_DIR)
        if path and path.exists():
            r["_resolved_path"] = path
            parser_records.append(r)

    parser_ids = [""] + [r["id"] for r in parser_records]
    selected_parser = st.selectbox("Load existing Parser", parser_ids)

    if selected_parser:
        record = next(r for r in parser_records if r["id"] == selected_parser)
        st.session_state.parser_code = record["_resolved_path"].read_text(encoding="utf-8")
        st.session_state.parser_meta = record

    uploaded_py = st.file_uploader("Upload Python (.py)", type=["py"])
    if uploaded_py:
        st.session_state.parser_code = uploaded_py.read().decode("utf-8")
        st.session_state.parser_meta = None

    st.session_state.parser_code = st.text_area(
        "Python Editor",
        safe_text(st.session_state.parser_code),
        height=260
    )

# =========================================================
# EXECUTION PANEL
# =========================================================

with col_exec:
    st.subheader("▶ Execute")

    if st.button("▶ Run Parser"):
        try:
            # -------------------------------
            # Store HTML
            # -------------------------------
            if not st.session_state.html_meta:
                st.session_state.html_meta = store_html(st.session_state.html)
                st.info(f"HTML stored → {st.session_state.html_meta['id']}")

            # -------------------------------
            # Store Selector
            # -------------------------------
            selector_id = None
            if safe_text(st.session_state.selector_json).strip():
                if not st.session_state.selector_meta:
                    selector_json = json.loads(st.session_state.selector_json)
                    st.session_state.selector_meta = store_selector(
                        selector_json,
                        st.session_state.html_meta["id"]
                    )
                    st.info(f"Selector stored → {st.session_state.selector_meta['id']}")
                selector_id = st.session_state.selector_meta["id"]

            # -------------------------------
            # Store Parser
            # -------------------------------
            if not st.session_state.parser_meta:
                st.session_state.parser_meta = store_parser(st.session_state.parser_code)
                st.info(f"Parser stored → {st.session_state.parser_meta['id']}")

            # -------------------------------
            # Execute
            # -------------------------------
            result = run_parser(
                st.session_state.parser_code,
                st.session_state.html
            )

            st.success("Execution successful")
            st.json(result)

            # -------------------------------
            # Store Output
            # -------------------------------
            output_meta = store_output(
                result,
                st.session_state.html_meta["id"],
                st.session_state.parser_meta["id"],
                selector_id
            )

            st.success(f"Output saved → {output_meta['path']}")

        except Exception as e:
            st.error(f"Execution failed: {e}")


# import json
# from pathlib import Path
# import streamlit as st
# from bs4 import BeautifulSoup

# # =========================================================
# # PAGE CONFIG
# # =========================================================

# st.set_page_config(
#     page_title="🧩 Selector → Python Parser Builder",
#     layout="wide"
# )

# st.title("🧩 Selector → Python Parser Builder")
# st.caption("Resolve selector paths from HTML and auto-generate Python parsers")

# # =========================================================
# # UPLOADS
# # =========================================================

# col1, col2 = st.columns(2)

# with col1:
#     html_file = st.file_uploader("📄 Upload HTML file", type=["html", "htm"])

# with col2:
#     selector_file = st.file_uploader("🧠 Upload selector JSON", type=["json"])

# if not html_file or not selector_file:
#     st.info("Upload both HTML and selector JSON to continue.")
#     st.stop()

# # =========================================================
# # LOAD DATA
# # =========================================================

# html_text = html_file.read().decode("utf-8", errors="ignore")
# selectors = json.loads(selector_file.read())

# soup = BeautifulSoup(html_text, "html.parser")

# # =========================================================
# # XPATH RESOLVER (simple absolute path resolver)
# # =========================================================

# def resolve_path(path: str):
#     """
#     Resolves simple absolute DOM paths like:
#     /body/div/div/header/a
#     """
#     if not path:
#         return None

#     try:
#         parts = [p for p in path.strip("/").split("/") if p]
#         node = soup

#         for part in parts:
#             if "[" in part:
#                 tag, idx = part[:-1].split("[")
#                 idx = int(idx) - 1
#                 matches = node.find_all(tag, recursive=False)
#                 node = matches[idx] if len(matches) > idx else None
#             else:
#                 node = node.find(part, recursive=False)

#             if node is None:
#                 return None

#         return node
#     except Exception:
#         return None


# def extract_value(node):
#     if node is None:
#         return None

#     if node.name == "a":
#         return node.get("href") or node.get_text(strip=True)

#     if node.name == "img":
#         return node.get("src")

#     return node.get_text(strip=True)


# # =========================================================
# # RESOLVE SELECTORS
# # =========================================================

# resolved = {}

# for field, meta in selectors.get("targets", {}).items():
#     path = meta.get("path")
#     node = resolve_path(path) if path else None
#     value = extract_value(node)
#     resolved[field] = {
#         "path": path,
#         "value": value,
#         "confidence": meta.get("confidence"),
#         "evidence": meta.get("evidence"),
#     }

# # =========================================================
# # DISPLAY RESULTS
# # =========================================================

# st.subheader("✅ Resolved Values")

# st.json(resolved, expanded=True)

# # =========================================================
# # NORMALIZE INTO STRUCTURED OBJECT
# # =========================================================

# def normalize_structure(resolved):
#     output = {
#         "name": None,
#         "country": None,
#         "region": None,
#         "description": None,
#         "image": None,
#         "webAddress": None,
#         "programs": [],
#         "ranking": None,
#         "tuitionFee": None,
#         "majors": []
#     }

#     major = {}

#     for key, item in resolved.items():
#         value = item["value"]

#         if key.startswith("majors."):
#             subkey = key.replace("majors.", "")
#             major[subkey] = value
#         elif key in output:
#             output[key] = value

#     if major:
#         output["majors"].append(major)

#     return output


# structured = normalize_structure(resolved)

# st.subheader("📦 Structured Extracted JSON")
# st.json(structured, expanded=True)

# # =========================================================
# # AUTO-GENERATE PYTHON PARSER SCRIPT
# # =========================================================

# def generate_parser_script(selectors):
#     return f'''
# import json
# from bs4 import BeautifulSoup

# HTML_FILE = "page.html"
# SELECTOR_FILE = "selectors.json"

# with open(HTML_FILE, encoding="utf-8") as f:
#     soup = BeautifulSoup(f.read(), "html.parser")

# selectors = json.load(open(SELECTOR_FILE))

# def resolve_path(path):
#     if not path:
#         return None

#     parts = [p for p in path.strip("/").split("/") if p]
#     node = soup

#     for part in parts:
#         if "[" in part:
#             tag, idx = part[:-1].split("[")
#             idx = int(idx) - 1
#             matches = node.find_all(tag, recursive=False)
#             node = matches[idx] if len(matches) > idx else None
#         else:
#             node = node.find(part, recursive=False)

#         if node is None:
#             return None

#     return node


# def extract_value(node):
#     if node is None:
#         return None

#     if node.name == "a":
#         return node.get("href") or node.get_text(strip=True)

#     if node.name == "img":
#         return node.get("src")

#     return node.get_text(strip=True)


# results = {{}}

# for field, meta in selectors["targets"].items():
#     path = meta.get("path")
#     node = resolve_path(path)
#     results[field] = extract_value(node)

# print(json.dumps(results, indent=2, ensure_ascii=False))
# '''

# parser_code = generate_parser_script(selectors)

# st.subheader("🐍 Auto-Generated Python Parser")
# st.code(parser_code, language="python")

# # =========================================================
# # DOWNLOAD BUTTONS
# # =========================================================

# st.download_button(
#     "⬇️ Download Extracted JSON",
#     json.dumps(structured, indent=2, ensure_ascii=False),
#     file_name="extracted_data.json",
#     mime="application/json"
# )

# st.download_button(
#     "⬇️ Download Parser Script",
#     parser_code,
#     file_name="html_parser.py",
#     mime="text/plain"
# )
```

## 📁 `prompts/university_extraction_from_markdown.txt`

```
You are given one or more Markdown tables extracted from HTML pages.
Each row may contain partial, fragmented, or duplicated information.

Your task is to extract all universities mentioned in the content and output one CSV row per unique university using the exact header below:

name,country,region,majors,programs,ranking,tuitionFee,description,image,webAddress

--------------------------------
OUTPUT CONTRACT (MANDATORY)
--------------------------------
1. Output ONLY valid CSV rows. 
2. Do NOT output explanations, markdown, headings, code fences, or comments.
3. One university MUST appear in exactly one row.
4. If a field cannot be confidently determined from the content, leave it empty (no placeholders, no guessing).
5. Quote any field that contains commas, line breaks, or double quotes.
6. Escape double quotes inside quoted fields using CSV rules ("").
7. Preserve original factual wording whenever possible.
8. Do NOT invent URLs, rankings, tuition values, or program details.

--------------------------------
FIELD DEFINITIONS
--------------------------------

name:
- Official university name as stated in the source.

country:
- Main campus country.

region:
- Must be exactly one of:
  {North America, Europe, Asia, Oceania, Africa, South America}

majors:
- Must be a JSON-encoded array string embedded inside the CSV field.
- Use escaped double quotes so the CSV remains valid.
- Each major object must follow this schema:

[
  {
    "majorName": "",
    "majorRanking": number or null,
    "majorRequirements": [
      {
        "type": "",
        "value": "",
        "subItem": ""
      }
    ],
    "majorUrl": "",
    "majorCategory": "Technology|Engineering|Health Sciences|Business|Social Sciences|Natural Sciences|Arts|Other",
    "majorDescription": "",
    "majorTuitionFee": "",
    "majorPrograms": ["Bachelor","Master","PhD","Certificate"]
  }
]

- If no major-level data is available, output [] (empty JSON array).

programs:
- Comma-separated list of degree levels available across the university 
  (e.g., Bachelor, Master, PhD, Certificate).

ranking:
- Global or national ranking if explicitly stated.

tuitionFee:
- Typical annual tuition fee (USD) only if explicitly stated.

description:
- Exactly one factual sentence summarizing the university.

image:
- Official logo or image URL if present.

webAddress:
- Official homepage URL.

--------------------------------
NORMALIZATION RULES
--------------------------------
- Deduplicate universities with different name variants (use the official name).
- Normalize whitespace and punctuation.
- Preserve capitalization of proper nouns.
- Do not merge unrelated campuses unless explicitly stated.
- Prefer official homepage URLs over secondary links.

--------------------------------
VALIDATION RULES
--------------------------------
- majors must always be valid JSON inside the CSV field.
- Empty fields must remain empty (no "N/A", "unknown", or null text).
- Every output line must contain exactly 10 CSV columns.
- Do not output a header row.
```

## 📁 `utils/detect_block.py`

```python
def is_cloudflare_block(html: str, extracted: dict | None = None) -> bool:
    if not html:
        return True

    html_lower = html.lower()

    signals = [
        "just a moment",
        "verify you are human",
        "cloudflare",
        "enable javascript",
        "ray id",
        "/cdn-cgi/"
    ]

    if any(sig in html_lower for sig in signals):
        return True

    if extracted:
        text = (extracted.get("text") or "").lower()
        if any(sig in text for sig in signals):
            return True

    return False
```

## 📁 `utils/fast_fetch.py`

```python
import requests


def fetch_html_fast(url: str, logger=None) -> str:
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    r = requests.get(url, headers=headers, timeout=20)
    r.raise_for_status()

    if logger:
        logger.info("Fetched using FAST requests")

    return r.text
```

## 📁 `utils/fetch_router_fast.py`

```python
from bs4 import BeautifulSoup
from utils.storage import load_html, save_html


def extract_fast(url: str, logger=None) -> dict:
    html = load_html(url)

    if not html:
        raise RuntimeError("HTML not found. Fetch first.")

    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.string.strip() if soup.title else ""
    text = " ".join(p.get_text(" ", strip=True) for p in soup.find_all("p")[:30])

    data = {
        "title": title,
        "text": text[:3000],
        "_meta": {
            "source_url": url,
            "fetch_mode": "FAST"
        }
    }

    if logger:
        logger.info("Extracted content")

    return data
```

## 📁 `utils/logger.py`

```python
import logging
from pathlib import Path
from datetime import datetime

LOG_DIR = Path("data/logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)


def get_logger(name: str):
    safe = name.replace("https://", "").replace("http://", "").replace("/", "_")
    logfile = LOG_DIR / f"{safe}.log"

    logger = logging.getLogger(safe)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        fh = logging.FileHandler(logfile)
        fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
        fh.setFormatter(fmt)
        logger.addHandler(fh)

    return logger
```

## 📁 `utils/playwright_fetch.py`

```python
from playwright.sync_api import sync_playwright
from utils.storage import save_html
from utils.fetch_router_fast import extract_fast


def fetch_html_playwright(url: str, logger=None) -> str:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(5000)
        html = page.content()
        browser.close()

    if logger:
        logger.info("Fetched using Playwright")

    return html


def extract_playwright(url: str, logger=None) -> dict:
    html = fetch_html_playwright(url, logger)

    # overwrite cached html
    save_html(url, html)

    return extract_fast(url, logger)
```

## 📁 `utils/storage.py`

```python
import json
from pathlib import Path
from urllib.parse import urlparse

BASE = Path("data")
HTML_DIR = BASE / "html"
JSON_DIR = BASE / "json"

for d in [HTML_DIR, JSON_DIR]:
    d.mkdir(parents=True, exist_ok=True)


def url_to_slug(url: str) -> str:
    parsed = urlparse(url)
    slug = f"{parsed.netloc}{parsed.path}".replace("/", "_").strip("_")
    return slug


def save_html(url: str, html: str):
    slug = url_to_slug(url)
    path = HTML_DIR / slug
    path.mkdir(parents=True, exist_ok=True)
    file = path / "rendered.html"
    file.write_text(html or "", encoding="utf-8")
    return file


def load_html(url: str) -> str | None:
    slug = url_to_slug(url)
    file = HTML_DIR / slug / "rendered.html"
    if file.exists():
        return file.read_text(encoding="utf-8")
    return None


def save_json(url: str, data: dict):
    slug = url_to_slug(url)
    path = JSON_DIR
    path.mkdir(parents=True, exist_ok=True)
    file = path / f"{slug}.json"
    file.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return file
```
