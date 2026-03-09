import json
import streamlit as st
from pathlib import Path

# -------------------------------------------------
# Page Config
# -------------------------------------------------
st.set_page_config(
    page_title="🔗 Tier Link Explorer",
    layout="wide"
)

st.title("🔗 Tier Link Explorer")
st.caption(
    "Cross-tier traceability across Pages, Modules, Data, Risks, and Concepts"
)

BASE_DOCS = Path("docs")

# -------------------------------------------------
# Project Selector
# -------------------------------------------------
st.subheader("📁 Select project")

project_paths = sorted(
    p.relative_to(BASE_DOCS)
    for p in BASE_DOCS.glob("*/*")
    if p.is_dir()
)

if not project_paths:
    st.error("❌ No projects found under docs/<group>/<project>/")
    st.stop()

selected_path = st.selectbox("Project path", project_paths)
PROJECT = BASE_DOCS / selected_path

st.caption(f"📍 Active path: `{PROJECT}`")

# -------------------------------------------------
# Safe JSON Loader
# -------------------------------------------------
def load_json(path: Path):
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        return {"__error__": str(e)}

def load_tier(project_path: Path, n: int):
    """
    Supports both tier_X.json and level_X.json
    """
    for fname in (f"tier_{n}.json", f"level_{n}.json"):
        path = project_path / fname
        if path.exists():
            return load_json(path)
    return None

# -------------------------------------------------
# Load Tiers
# -------------------------------------------------
tiers = {
    f"tier_{i}": load_tier(PROJECT, i)
    for i in range(1, 8)
}

links = load_json(PROJECT / "links.json") or {}

# -------------------------------------------------
# JSON Path Debugger (CRITICAL)
# -------------------------------------------------
st.subheader("🧪 JSON Path Debugger")

debug_rows = []

for i in range(1, 8):
    for fname in (f"tier_{i}.json", f"level_{i}.json"):
        path = PROJECT / fname
        debug_rows.append({
            "file": fname,
            "exists": path.exists(),
            "full_path": str(path)
        })

links_path = PROJECT / "links.json"
debug_rows.append({
    "file": "links.json",
    "exists": links_path.exists(),
    "full_path": str(links_path)
})

st.table(debug_rows)

st.divider()

# -------------------------------------------------
# Tier Availability
# -------------------------------------------------
st.subheader("📊 Tier Availability")

cols = st.columns(7)
for i, col in enumerate(cols, start=1):
    with col:
        st.markdown(
            f"**Tier {i}**<br>"
            + ("🟢 Loaded" if tiers[f"tier_{i}"] else "⚪ Missing"),
            unsafe_allow_html=True
        )

st.divider()

# -------------------------------------------------
# Tier 1 — System Overview
# -------------------------------------------------
if tiers["tier_1"]:
    st.subheader("🏗 Tier 1 — System Overview")
    st.json(tiers["tier_1"])

# -------------------------------------------------
# Tier 2 — Pages
# -------------------------------------------------
if tiers["tier_2"]:
    st.subheader("📄 Tier 2 — Pages")

    pages = tiers["tier_2"].get("pages", [])
    if pages:
        page_files = [p["file"] for p in pages]
        selected_page = st.selectbox("Select page", page_files)

        page_data = next(p for p in pages if p["file"] == selected_page)
        st.json(page_data)

        page_key = f"page:{selected_page}"
        if page_key in links:
            st.markdown("### 🔗 Linked Components")
            st.write("**Modules:**", links[page_key].get("uses_modules", []))
            st.write("**Functions:**", links[page_key].get("functions_called", []))
            st.write("**Data Outputs:**", links[page_key].get("outputs_data", []))
    else:
        st.info("No pages defined in Tier 2")

# -------------------------------------------------
# Tier 3 — Modules
# -------------------------------------------------
if tiers["tier_3"]:
    st.subheader("🧠 Tier 3 — Modules")

    modules = tiers["tier_3"].get("modules", [])
    if modules:
        module_files = [m["file"] for m in modules]
        selected_module = st.selectbox("Select module", module_files)

        module_data = next(m for m in modules if m["file"] == selected_module)
        st.json(module_data)

        module_key = f"module:{selected_module}"
        if module_key in links:
            st.markdown("### 🔗 Linked Components")
            st.write("**Used by Pages:**", links[module_key].get("used_by_pages", []))
            st.write("**Reads Data:**", links[module_key].get("reads_data", []))
            st.write("**Writes Data:**", links[module_key].get("writes_data", []))
    else:
        st.info("No modules defined in Tier 3")

# -------------------------------------------------
# Tier 4 — Data Entities
# -------------------------------------------------
if tiers["tier_4"]:
    st.subheader("📦 Tier 4 — Data Entities")

    entities = tiers["tier_4"].get("data_entities", {})
    if entities:
        entity_files = list(entities.keys())
        selected_entity = st.selectbox("Select data entity", entity_files)

        st.json(entities[selected_entity])

        data_key = f"data:{selected_entity}"
        if data_key in links:
            st.markdown("### 🔗 Linked Components")
            st.write("**Used in Pages:**", links[data_key].get("used_in_pages", []))
            st.write("**Read by Modules:**", links[data_key].get("read_by_modules", []))
            st.write("**Written by Modules:**", links[data_key].get("written_by_modules", []))
    else:
        st.info("No data entities defined")

# -------------------------------------------------
# Tier 6 — Risks & Audit
# -------------------------------------------------
if tiers["tier_6"]:
    st.subheader("⚠️ Tier 6 — Risks & Audit")

    tier6 = tiers["tier_6"].get("tier_6", {})
    risks = tier6.get("identified_risks", [])

    if risks:
        for r in risks:
            with st.expander(f"{r['risk']} ({r['severity']})"):
                st.write("Affected Area:", r["affected_area"])
    else:
        st.info("No risks documented")

# -------------------------------------------------
# Tier 7 — Domain Knowledge
# -------------------------------------------------
if tiers["tier_7"]:
    st.subheader("📚 Tier 7 — Domain Knowledge")

    st.markdown("### Glossary")
    st.json(tiers["tier_7"].get("domain_glossary", {}))

    st.markdown("### Concept Graph")
    st.json(tiers["tier_7"].get("concept_graph", {}))

    st.markdown("### Documentation Gaps")
    st.json(tiers["tier_7"].get("documentation_gaps", []))

# -------------------------------------------------
# Raw Links Debug
# -------------------------------------------------
with st.expander("🧩 Raw Link Index (Debug)"):
    st.json(links)
