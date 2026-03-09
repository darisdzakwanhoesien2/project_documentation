import json
import streamlit as st
from pathlib import Path
import networkx as nx

# -------------------------------------------------
# Page Config
# -------------------------------------------------
st.set_page_config(
    page_title="🧩 Orphan Node Explorer",
    layout="wide"
)

st.title("🧩 Orphan Node Explorer")
st.caption(
    "Identify pages, modules, data, risks, or concepts that are not connected to the system graph"
)

BASE_DOCS = Path("docs")

# -------------------------------------------------
# Project Selector
# -------------------------------------------------
projects = sorted(
    p.relative_to(BASE_DOCS)
    for p in BASE_DOCS.glob("*/*")
    if p.is_dir()
)

if not projects:
    st.error("No projects found under docs/<group>/<project>/")
    st.stop()

selected = st.selectbox("Select project", projects)
PROJECT = BASE_DOCS / selected

st.caption(f"📍 Active project: `{PROJECT}`")

# -------------------------------------------------
# Load tiers
# -------------------------------------------------
def load_tier(n):
    for fname in (f"tier_{n}.json", f"level_{n}.json"):
        p = PROJECT / fname
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    return None

tiers = {i: load_tier(i) for i in range(1, 8)}

# -------------------------------------------------
# Build Graph (same logic as KG page)
# -------------------------------------------------
G = nx.DiGraph()

def add_node(id, label, kind, tier):
    G.add_node(id, label=label, kind=kind, tier=tier)

def add_edge(src, dst, rel):
    if src in G and dst in G:
        G.add_edge(src, dst, relation=rel)

# ---- Tier 2: Pages
if tiers[2]:
    for p in tiers[2].get("pages", []):
        add_node(f"page:{p['file']}", p["title"], "page", 2)

# ---- Tier 3: Modules & Functions
if tiers[3]:
    for m in tiers[3].get("modules", []):
        mid = f"module:{m['file']}"
        add_node(mid, m["file"], "module", 3)
        for fn in m.get("key_functions", []):
            fid = f"function:{m['file']}::{fn}"
            add_node(fid, fn, "function", 3)
            add_edge(mid, fid, "defines")

# ---- Tier 4: Data
if tiers[4]:
    for name in tiers[4].get("data_entities", {}):
        add_node(f"data:{name}", name, "data", 4)

# ---- Tier 5: Traceability
if tiers[5]:
    for page, info in tiers[5].get("page_module_traceability", {}).items():
        for m in info.get("modules_used", []):
            add_edge(f"page:{page}", f"module:{m}", "uses")

# ---- Tier 6: Risks
if tiers[6]:
    for r in tiers[6].get("tier_6", {}).get("identified_risks", []):
        add_node(f"risk:{r['risk']}", r["risk"], "risk", 6)

# ---- Tier 7: Concepts
if tiers[7]:
    for c in tiers[7].get("domain_glossary", {}):
        add_node(f"concept:{c}", c, "concept", 7)

# -------------------------------------------------
# Find Orphan Nodes
# -------------------------------------------------
orphans = [
    (n, d)
    for n, d in G.nodes(data=True)
    if G.degree(n) == 0
]

# -------------------------------------------------
# Summary
# -------------------------------------------------
st.subheader("📊 Orphan Node Summary")

if not orphans:
    st.success("🎉 No orphan nodes found — system is fully connected!")
    st.stop()

summary = {}
for _, d in orphans:
    summary[d["kind"]] = summary.get(d["kind"], 0) + 1

st.json(summary)

st.divider()

# -------------------------------------------------
# Orphan Browser
# -------------------------------------------------
st.subheader("🔍 Orphan Node Explorer")

kinds = sorted(set(d["kind"] for _, d in orphans))
selected_kind = st.selectbox("Filter by node type", ["All"] + kinds)

filtered = [
    (n, d) for n, d in orphans
    if selected_kind == "All" or d["kind"] == selected_kind
]

for node_id, meta in filtered:
    with st.expander(f"{meta['kind'].upper()} → {meta['label']}"):
        st.markdown(f"**Node ID:** `{node_id}`")
        st.markdown(f"**Tier:** {meta['tier']}")
        st.markdown("**Why this might be orphaned:**")
        st.markdown(
            "- No page/module/data references detected\n"
            "- Missing traceability entry\n"
            "- Concept-only documentation\n"
            "- Incomplete Tier JSON linkage"
        )

        st.markdown("**Suggested Actions:**")
        st.markdown(
            "- Link this node in Tier 5 (traceability)\n"
            "- Reference it from a page or module\n"
            "- Mark as intentional standalone\n"
            "- Remove if deprecated"
        )

# -------------------------------------------------
# Raw Debug
# -------------------------------------------------
with st.expander("🧪 Raw Orphan Node Data"):
    st.json([
        {
            "node_id": n,
            "label": d["label"],
            "kind": d["kind"],
            "tier": d["tier"]
        }
        for n, d in orphans
    ])
