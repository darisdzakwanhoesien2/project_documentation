import json
import streamlit as st
from pathlib import Path
from utils.storage import read_json

# =================================================
# App Config
# =================================================
st.set_page_config(
    page_title="📚 Full-Stack Documentation System",
    layout="wide"
)

BASE = Path(__file__).resolve().parent
EX = BASE / "extracted"
DOCS = BASE / "docs"

st.title("📚 Full-Stack Documentation System")
st.caption("Audit-ready documentation, traceability & architecture")

# =================================================
# Helpers (CRITICAL)
# =================================================
def normalize_page_links(raw):
    """
    Accepts:
    - { "_status": "...", "links": {...} }
    - { "page.py": {...} }
    - invalid / partial data

    Returns:
    { "page.py": {...} }
    """
    if not isinstance(raw, dict):
        return {}

    if "links" in raw and isinstance(raw["links"], dict):
        return raw["links"]

    # Filter out metadata keys
    return {
        k: v for k, v in raw.items()
        if isinstance(v, dict)
    }


def extract_score(score):
    """
    Handles all known doc_score.json variants
    """
    if not isinstance(score, dict):
        return None

    return (
        score.get("overall_percent")
        or score.get("percent")
        or score.get("score")
    )


# =================================================
# Sidebar: Codebase Selection
# =================================================
if not EX.exists():
    st.error("❌ No extracted directory found. Run run_full_extraction.py first.")
    st.stop()

codebases = sorted(p.name for p in EX.iterdir() if p.is_dir())

if not codebases:
    st.warning("No extracted codebases found.")
    st.stop()

codebase = st.sidebar.selectbox("Select codebase", codebases)

# =================================================
# Load Core Files
# =================================================
summary = read_json(EX / codebase / "summary.json", default={})
raw_links = read_json(EX / codebase / "page_module_links.json", default={})
score = read_json(EX / codebase / "doc_score.json", default={})
modules = read_json(EX / codebase / "modules.json", default=[])
utils = read_json(EX / codebase / "utils.json", default=[])
data_inventory = read_json(EX / codebase / "data_inventory.json", default={})

links = normalize_page_links(raw_links)

# =================================================
# System Overview
# =================================================
st.subheader("📊 System Overview")

if summary:
    st.json(summary)
else:
    st.info("No summary.json found.")

percent = extract_score(score)

if percent is None:
    st.metric("Documentation Completeness", "N/A")
else:
    st.metric("Documentation Completeness", f"{percent}%")

# =================================================
# Architecture Diagram
# =================================================
st.subheader("📈 Architecture Diagram (Mermaid)")

mmd = DOCS / codebase / "architecture" / "architecture.mmd"

if mmd.exists():
    st.markdown(f"```mermaid\n{mmd.read_text()}\n```")
else:
    st.info("Architecture diagram not generated yet.")

# =================================================
# Page → Module → Function Traceability
# =================================================
st.subheader("🔗 Page → Module → Function Traceability")

if not links:
    st.info("No page-module links available (UI-only or missing analysis).")
else:
    for page, info in links.items():
        if not isinstance(info, dict):
            continue

        with st.expander(page):
            st.write("**Modules:**", info.get("uses_modules", []))
            st.write("**Functions:**", info.get("function_calls", []))
            st.write("**Architecture:**", info.get("architecture", "unknown"))

# =================================================
# Backend Modules
# =================================================
st.subheader("🧠 Backend Modules")

if isinstance(modules, list) and modules:
    for m in modules:
        if isinstance(m, dict):
            with st.expander(m.get("file", "unknown")):
                for fn in m.get("functions", []):
                    st.code(
                        f"{fn.get('function','unknown')}("
                        f"{', '.join(fn.get('args', []))})"
                    )
else:
    st.info("No backend modules documented.")

# =================================================
# Utils Layer
# =================================================
st.subheader("🔧 Utils Layer")

if isinstance(utils, list) and utils:
    for u in utils:
        if not isinstance(u, dict):
            continue

        with st.expander(u.get("file", "unknown")):
            for fn in u.get("functions", []):
                st.code(
                    f"{fn.get('function','unknown')}("
                    f"{', '.join(fn.get('args', []))})"
                )
else:
    st.info("No utils documented.")

# =================================================
# Data Inventory
# =================================================
st.subheader("📦 Data Inventory")

if data_inventory:
    st.json(data_inventory)
else:
    st.info("No data inventory found.")

# =================================================
# AI Suggestions
# =================================================
st.subheader("🧠 AI Documentation Suggestions")

ai_path = DOCS / codebase / "ai_suggestions.json"
ai = read_json(ai_path, default=[])

if isinstance(ai, list) and ai:
    for s in ai:
        st.write(f"- **{s.get('target','unknown')}** → {s.get('suggestion','')}")
else:
    st.info("No AI suggestions available.")

# =================================================
# Footer
# =================================================
st.divider()
st.caption("✔ Documentation system running in safe, schema-tolerant mode")


# import json
# import streamlit as st
# from pathlib import Path

# st.set_page_config(
#     page_title="📚 Full-Stack Documentation Tracker",
#     layout="wide"
# )

# st.title("📚 Full-Stack Documentation Tracker")
# st.caption("Track, audit, and manage full-stack project documentation")

# st.markdown("""
# Use the sidebar to navigate:
# - **Overview** → Progress & summary
# - **Documentation Table** → Editable master list
# - **Checklist** → Completion tracking
# """)

# from utils.storage import read_json

# st.set_page_config(
#     page_title="📚 Codebase Documentation System",
#     layout="wide"
# )

# BASE = Path(__file__).resolve().parent
# EXTRACTED = BASE / "extracted"
# DOCS = BASE / "docs"

# st.title("📚 Documentation System")
# st.caption("Automatic documentation from existing codebases")

# # -------------------------------------------------
# # Select Codebase
# # -------------------------------------------------
# codebases = sorted([p.name for p in EXTRACTED.iterdir() if p.is_dir()])

# if not codebases:
#     st.warning("No extracted codebases found. Run extract_utils.py first.")
#     st.stop()

# codebase = st.selectbox("Select codebase", codebases)

# st.divider()

# # -------------------------------------------------
# # Load Utils Documentation
# # -------------------------------------------------
# utils_path = EXTRACTED / codebase / "utils.json"
# utils_docs = read_json(utils_path, default=[])

# st.header("🧠 Utils Layer Documentation")

# if not utils_docs:
#     st.info("No utils documentation found.")
#     st.stop()

# for file in utils_docs:
#     st.subheader(f"📄 {file['file']}")

#     if not file["functions"]:
#         st.caption("No functions defined.")
#         continue

#     for fn in file["functions"]:
#         with st.expander(f"🔧 {fn['function']}({', '.join(fn['args'])})"):
#             st.markdown("**Arguments**")
#             st.code(", ".join(fn["args"]) or "None")

#             st.markdown("**Docstring**")
#             st.write(fn["docstring"] or "_No docstring provided_")



# st.set_page_config(layout="wide")
# st.title("📚 Codebase Documentation & Traceability")

# codebase = st.selectbox("Select codebase", sorted(p.name for p in EX.iterdir()))

# links = json.loads((EX / codebase / "page_module_links.json").read_text())
# score = json.loads((EX / codebase / "doc_score.json").read_text())

# st.metric("Documentation completeness", f"{score['overall_percent']}%")

# for page, info in links.items():
#     with st.expander(page):
#         st.write("**Modules used:**", info["uses_modules"])
#         st.write("**Functions:**", info["function_calls"])
