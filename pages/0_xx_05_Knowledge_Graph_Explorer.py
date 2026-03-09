import json
import streamlit as st
from pathlib import Path
import networkx as nx
from pyvis.network import Network
import tempfile

# -------------------------------------------------
# Page Config
# -------------------------------------------------
st.set_page_config(
    page_title="🧠 Knowledge Graph Explorer",
    layout="wide"
)

st.title("🧠 Knowledge Graph Explorer")
st.caption("Semantic knowledge graph generated from Tier 1–7 documentation JSON")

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
# JSON Loader
# -------------------------------------------------
def load_tier(n):
    for name in (f"tier_{n}.json", f"level_{n}.json"):
        p = PROJECT / name
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    return None

tiers = {i: load_tier(i) for i in range(1, 8)}

# -------------------------------------------------
# Build Knowledge Graph
# -------------------------------------------------
G = nx.DiGraph()

def add_node(id, label, kind, tier):
    G.add_node(id, label=label, kind=kind, tier=tier)

def add_edge(src, dst, rel):
    if src in G and dst in G:
        G.add_edge(src, dst, relation=rel)

# -------------------------------------------------
# Tier 2 — Pages
# -------------------------------------------------
if tiers[2]:
    for p in tiers[2].get("pages", []):
        pid = f"page:{p['file']}"
        add_node(pid, p["title"], "page", 2)

# -------------------------------------------------
# Tier 3 — Modules & Functions
# -------------------------------------------------
if tiers[3]:
    for m in tiers[3].get("modules", []):
        mid = f"module:{m['file']}"
        add_node(mid, m["file"], "module", 3)

        for fn in m.get("key_functions", []):
            fid = f"function:{m['file']}::{fn}"
            add_node(fid, fn, "function", 3)
            add_edge(mid, fid, "defines")

# -------------------------------------------------
# Tier 4 — Data Entities
# -------------------------------------------------
if tiers[4]:
    for name, meta in tiers[4].get("data_entities", {}).items():
        did = f"data:{name}"
        add_node(did, name, "data", 4)

# -------------------------------------------------
# Tier 5 — Page ↔ Module Traceability
# -------------------------------------------------
if tiers[5]:
    for page, info in tiers[5].get("page_module_traceability", {}).items():
        pnode = f"page:{page}"
        for m in info.get("modules_used", []):
            mnode = f"module:{m}"
            add_edge(pnode, mnode, "uses")

# -------------------------------------------------
# Tier 6 — Risks
# -------------------------------------------------
if tiers[6]:
    for r in tiers[6].get("tier_6", {}).get("identified_risks", []):
        rid = f"risk:{r['risk']}"
        add_node(rid, r["risk"], "risk", 6)

# -------------------------------------------------
# Tier 7 — Concepts
# -------------------------------------------------
if tiers[7]:
    for concept, desc in tiers[7].get("domain_glossary", {}).items():
        cid = f"concept:{concept}"
        add_node(cid, concept, "concept", 7)

# -------------------------------------------------
# Controls
# -------------------------------------------------
st.subheader("🎛 Graph Controls")

kinds = sorted({G.nodes[n]["kind"] for n in G.nodes})
enabled_kinds = st.multiselect(
    "Show node types",
    kinds,
    default=kinds
)

# -------------------------------------------------
# PyVis Visualization
# -------------------------------------------------
net = Network(
    height="650px",
    width="100%",
    bgcolor="#ffffff",
    font_color="black",
    directed=True
)

COLORS = {
    "page": "#4CAF50",
    "module": "#2196F3",
    "function": "#03A9F4",
    "data": "#FF9800",
    "risk": "#F44336",
    "concept": "#9C27B0",
}

for n, attrs in G.nodes(data=True):
    if attrs["kind"] not in enabled_kinds:
        continue

    net.add_node(
        n,
        label=attrs["label"],
        title=f"{attrs['kind']} (Tier {attrs['tier']})",
        color=COLORS.get(attrs["kind"], "#999999")
    )

for u, v, e in G.edges(data=True):
    if u in net.node_ids and v in net.node_ids:
        net.add_edge(u, v, label=e["relation"])

# -------------------------------------------------
# Render Graph
# -------------------------------------------------
with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as tmp:
    net.save_graph(tmp.name)
    st.components.v1.html(
        open(tmp.name, "r", encoding="utf-8").read(),
        height=700
    )

# -------------------------------------------------
# Debug Views
# -------------------------------------------------
with st.expander("🧪 Raw Graph Nodes"):
    st.json(dict(G.nodes(data=True)))

with st.expander("🧪 Raw Graph Edges"):
    st.json([
        {"from": u, "to": v, "relation": d["relation"]}
        for u, v, d in G.edges(data=True)
    ])
