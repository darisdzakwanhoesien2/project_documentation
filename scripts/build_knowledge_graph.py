"""
Build Knowledge Graph with Structured Error Logging

- Prefers curated graph files if present
- Logs dangling edges and invalid nodes to timestamped JSON
- Produces interactive PyVis HTML
"""

import json
from pathlib import Path
from datetime import datetime
import networkx as nx
from pyvis.network import Network

# -------------------------------------------------
# Configuration
# -------------------------------------------------
BASE = Path("docs/esg_project/esg-birru/improved")
LOG_DIR = BASE / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_HTML = BASE / "knowledge_graph.html"

# Prefer curated files
NODES_CURATED = BASE / "graph_nodes_curated.json"
EDGES_CURATED = BASE / "graph_edges_curated.json"

NODES_RAW = BASE / "graph_nodes.json"
EDGES_RAW = BASE / "graph_edges.json"

# -------------------------------------------------
# Resolve input files
# -------------------------------------------------
nodes_path = NODES_CURATED if NODES_CURATED.exists() else NODES_RAW
edges_path = EDGES_CURATED if EDGES_CURATED.exists() else EDGES_RAW

if not nodes_path.exists() or not edges_path.exists():
    raise FileNotFoundError("Missing graph node/edge files. Run improve_json.py first.")

print(f"📦 Using nodes: {nodes_path.name}")
print(f"📦 Using edges: {edges_path.name}")

# -------------------------------------------------
# Load data
# -------------------------------------------------
nodes = json.loads(nodes_path.read_text(encoding="utf-8"))
edges = json.loads(edges_path.read_text(encoding="utf-8"))

# -------------------------------------------------
# Initialize logging
# -------------------------------------------------
timestamp = datetime.now().strftime("%Y-%m-%dT%H-%M-%S")
log_file = LOG_DIR / f"build_knowledge_graph_{timestamp}.json"

log = {
    "timestamp": timestamp,
    "nodes_source": nodes_path.name,
    "edges_source": edges_path.name,
    "summary": {
        "total_nodes_loaded": len(nodes),
        "total_edges_loaded": len(edges),
        "edges_added": 0,
        "edges_skipped": 0
    },
    "issues": []
}

# -------------------------------------------------
# Build NetworkX graph
# -------------------------------------------------
G = nx.DiGraph()

# Add nodes
for n in nodes:
    if not isinstance(n, dict) or "id" not in n or "type" not in n:
        log["issues"].append({
            "type": "invalid_node",
            "node": n
        })
        print(f"⚠️ Invalid node skipped: {n}")
        continue

    G.add_node(
        n["id"],
        label=n["id"],
        type=n["type"],
        title=json.dumps(n, indent=2)
    )

# Add edges
for e in edges:
    src = e.get("source")
    dst = e.get("target")
    rel = e.get("relation", "RELATED_TO")

    if not src or not dst:
        log["issues"].append({
            "type": "invalid_edge",
            "edge": e
        })
        log["summary"]["edges_skipped"] += 1
        print(f"⚠️ Invalid edge skipped: {e}")
        continue

    if src not in G or dst not in G:
        log["issues"].append({
            "type": "dangling_edge",
            "source": src,
            "target": dst,
            "relation": rel
        })
        log["summary"]["edges_skipped"] += 1
        print(f"⚠️ Dangling edge skipped: {src} → {dst}")
        continue

    G.add_edge(src, dst, label=rel)
    log["summary"]["edges_added"] += 1

# -------------------------------------------------
# Visualization (PyVis)
# -------------------------------------------------
net = Network(
    height="900px",
    width="100%",
    directed=True,
    bgcolor="#ffffff",
    font_color="#000000",
    notebook=False
)

net.from_nx(G)

COLOR_MAP = {
    "system": "#ffcc00",
    "page": "#4caf50",
    "module": "#2196f3",
    "function": "#90caf9",
    "data_entity": "#ff9800",
    "concept": "#9c27b0",
    "risk": "#f44336",
    "assumption": "#795548",
    "rule": "#607d8b"
}

for node in net.nodes:
    node_type = G.nodes[node["id"]].get("type", "unknown")
    node["color"] = COLOR_MAP.get(node_type, "#cccccc")
    node["size"] = 18

for edge in net.edges:
    edge["arrows"] = "to"
    edge["font"] = {"size": 10}

net.set_options("""
var options = {
  "physics": {
    "enabled": true,
    "solver": "forceAtlas2Based",
    "forceAtlas2Based": {
      "gravitationalConstant": -60,
      "springLength": 120,
      "springConstant": 0.08
    },
    "stabilization": {
      "iterations": 150
    }
  }
}
""")

net.write_html(str(OUTPUT_HTML))

# -------------------------------------------------
# Write log
# -------------------------------------------------
log_file.write_text(json.dumps(log, indent=2), encoding="utf-8")

print("✅ Knowledge graph generated")
print(f"📄 Output: {OUTPUT_HTML.resolve()}")
print(f"🧾 Log written: {log_file.resolve()}")


# """
# Build Knowledge Graph from Improved / Curated JSON

# Priority order:
# 1. graph_nodes_curated.json / graph_edges_curated.json
# 2. graph_nodes.json / graph_edges.json

# Output:
# - knowledge_graph.html (interactive, PyVis)
# """

# import json
# from pathlib import Path
# import networkx as nx
# from pyvis.network import Network

# # -------------------------------------------------
# # Configuration
# # -------------------------------------------------
# BASE = Path("docs/esg_project/esg-birru/improved")
# OUTPUT_HTML = BASE / "knowledge_graph.html"

# # Prefer curated files
# NODES_CURATED = BASE / "graph_nodes_curated.json"
# EDGES_CURATED = BASE / "graph_edges_curated.json"

# NODES_RAW = BASE / "graph_nodes.json"
# EDGES_RAW = BASE / "graph_edges.json"

# # -------------------------------------------------
# # File resolution
# # -------------------------------------------------
# nodes_path = NODES_CURATED if NODES_CURATED.exists() else NODES_RAW
# edges_path = EDGES_CURATED if EDGES_CURATED.exists() else EDGES_RAW

# if not nodes_path.exists() or not edges_path.exists():
#     raise FileNotFoundError(
#         "Missing graph JSON files. Run improve_json.py first."
#     )

# print(f"📦 Using nodes: {nodes_path.name}")
# print(f"📦 Using edges: {edges_path.name}")

# # -------------------------------------------------
# # Load JSON
# # -------------------------------------------------
# nodes = json.loads(nodes_path.read_text(encoding="utf-8"))
# edges = json.loads(edges_path.read_text(encoding="utf-8"))

# # -------------------------------------------------
# # Build NetworkX graph
# # -------------------------------------------------
# G = nx.DiGraph()

# # Add nodes
# for n in nodes:
#     if "id" not in n or "type" not in n:
#         print(f"⚠️ Skipping invalid node: {n}")
#         continue

#     G.add_node(
#         n["id"],
#         label=n["id"],
#         type=n["type"],
#         title=json.dumps(n, indent=2)
#     )

# # Add edges (skip dangling references)
# for e in edges:
#     src = e.get("source")
#     dst = e.get("target")
#     rel = e.get("relation", "RELATED_TO")

#     if not src or not dst:
#         print(f"⚠️ Invalid edge (missing source/target): {e}")
#         continue

#     if src not in G or dst not in G:
#         print(f"⚠️ Dangling edge skipped: {src} → {dst}")
#         continue

#     G.add_edge(src, dst, label=rel)

# # -------------------------------------------------
# # PyVis visualization
# # -------------------------------------------------
# net = Network(
#     height="900px",
#     width="100%",
#     directed=True,
#     bgcolor="#ffffff",
#     font_color="#000000",
#     notebook=False
# )

# net.from_nx(G)

# # -------------------------------------------------
# # Node styling by type
# # -------------------------------------------------
# COLOR_MAP = {
#     "system": "#ffcc00",
#     "page": "#4caf50",
#     "module": "#2196f3",
#     "function": "#90caf9",
#     "data_entity": "#ff9800",
#     "concept": "#9c27b0",
#     "risk": "#f44336",
#     "assumption": "#795548",
#     "rule": "#607d8b"
# }

# for node in net.nodes:
#     node_id = node["id"]
#     node_type = G.nodes[node_id].get("type", "unknown")

#     node["color"] = COLOR_MAP.get(node_type, "#cccccc")
#     node["shape"] = "dot"
#     node["size"] = 18

# # -------------------------------------------------
# # Edge styling
# # -------------------------------------------------
# for edge in net.edges:
#     edge["arrows"] = "to"
#     edge["font"] = {"size": 10}

# # -------------------------------------------------
# # Physics tuning (stable + readable)
# # -------------------------------------------------
# net.set_options("""
# var options = {
#   "physics": {
#     "enabled": true,
#     "solver": "forceAtlas2Based",
#     "forceAtlas2Based": {
#       "gravitationalConstant": -60,
#       "springLength": 120,
#       "springConstant": 0.08
#     },
#     "stabilization": {
#       "iterations": 150
#     }
#   }
# }
# """)

# # -------------------------------------------------
# # Write output
# # -------------------------------------------------
# net.write_html(str(OUTPUT_HTML))

# print("✅ Knowledge graph generated")
# print(f"📄 Output: {OUTPUT_HTML.resolve()}")


# import json
# import networkx as nx
# from pyvis.network import Network
# from pathlib import Path

# BASE = Path("docs/esg_project/esg-birru/improved")

# nodes = json.loads((BASE / "graph_nodes.json").read_text())
# edges = json.loads((BASE / "graph_edges.json").read_text())

# G = nx.DiGraph()

# # Add nodes
# for n in nodes:
#     G.add_node(
#         n["id"],
#         label=n["id"],
#         type=n["type"],
#         title=str(n)
#     )

# # Add edges
# for e in edges:
#     G.add_edge(
#         e["source"],
#         e["target"],
#         label=e["relation"]
#     )

# # Visualize
# net = Network(
#     height="800px",
#     width="100%",
#     directed=True,
#     notebook=False
# )

# net.from_nx(G)

# # Styling
# for node in net.nodes:
#     t = G.nodes[node["id"]]["type"]
#     node["color"] = {
#         "system": "#ffcc00",
#         "page": "#4caf50",
#         "module": "#2196f3",
#         "function": "#90caf9",
#         "data_entity": "#ff9800",
#         "concept": "#9c27b0",
#         "risk": "#f44336"
#     }.get(t, "#cccccc")

# net.write_html("knowledge_graph.html")
# print("✅ Knowledge graph written to knowledge_graph.html")