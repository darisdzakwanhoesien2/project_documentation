# 📦 Full Code Dump — `education/knowledge_graph`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
# knowledge_graph

python merging.py
python generate_flashcard.py
streamlit run app_streamlit.py

codebase/esg_project/thesis_pre_processing

Tools for Prompting:
1. https://grok.com/c/8ba9b602-ab42-400e-b047-bca0bc2f4049

1. Numerical Matrix: 1, 4, 7, 10: https://grok.com/c/da3ed06b-500e-4bdd-a602-32ddfc9fa6a9
2. Numerical Matrix: 2, 5, 8, 11: https://grok.com/c/8ba9b602-ab42-400e-b047-bca0bc2f4049
3. Numerical Matrix: 3, 6, 9: https://grok.com/c/eb638b03-5f0a-49f1-b948-102ecb4e79b7

1. Introduction to Optimization: Interesting issue that there is no much connection for the nodes/sparse https://grok.com/c/862353ec-7595-4648-ac67-b3c4192ed7b6

Let's extract topics from this PDF and check with the list of completed_nodes and incompleted_nodes
```

## 📁 `analyze_graph.py`

```python
# =======================================
# analyze_graph.py
# =======================================
import json
import networkx as nx
from networkx.algorithms import community


def load_graph_from_json(json_path: str):
    """Load graph structure from a merged JSON file."""
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    G = nx.DiGraph()
    for node, props in data["nodes"].items():
        G.add_node(node, **props)
    for edge in data["edges"]:
        G.add_edge(edge["source"], edge["target"], type=edge["type"])
    return G


def structural_summary(json_path: str = "merged_graph.json"):
    """
    Analyze structural properties of a knowledge graph.
    Works for directed graphs but converts to undirected for community detection.
    """
    G = load_graph_from_json(json_path)

    # --- Compute key metrics ---
    degree_centrality = nx.degree_centrality(G)
    betweenness = nx.betweenness_centrality(G)

    # Convert to undirected for community detection
    G_undirected = G.to_undirected()
    communities = community.label_propagation_communities(G_undirected)

    # --- Extract highlights ---
    top_nodes = sorted(degree_centrality.items(), key=lambda x: x[1], reverse=True)[:10]
    bridges = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:10]

    structural = {
        "Total Nodes": len(G.nodes),
        "Total Edges": len(G.edges),
        "Top Central Concepts": [n for n, _ in top_nodes],
        "Bridging Nodes": [n for n, _ in bridges],
        "Communities": [list(c)[:8] for c in communities],  # show up to 8 nodes per cluster
    }

    return structural


def export_summary_to_file(summary: dict, output_path: str = "graph_summary.json"):
    """Save structural summary results to a JSON file."""
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    return output_path
```

## 📁 `app_streamlit.py`

```python
import streamlit as st
import json
import networkx as nx
from pyvis.network import Network
from pathlib import Path
import tempfile
from datetime import datetime
import random
from analyze_graph import structural_summary

# ==============================
# --- CONFIGURATION ---
# ==============================
GRAPH_FILE = "merged_graph.json"
MERGE_LOG = "merge_log.txt"

# ==============================
# --- STREAMLIT SETTINGS ---
# ==============================
st.set_page_config(page_title="Knowledge Graph Explorer", layout="wide")
st.title("🧠 Knowledge Graph Explorer")

# ==============================
# --- LOAD GRAPH ---
# ==============================
if not Path(GRAPH_FILE).exists():
    st.error("merged_graph.json not found. Please run build_graph.py first.")
    st.stop()

with open(GRAPH_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

# --- Build NetworkX graph ---
G = nx.DiGraph()
for node_name, props in data["nodes"].items():
    G.add_node(node_name, **props)
for edge in data["edges"]:
    G.add_edge(edge["source"], edge["target"], type=edge["type"])

# ==============================
# --- HELPER FUNCTIONS ---
# ==============================
def save_graph(graph_data):
    """Save merged graph to file."""
    with open(GRAPH_FILE, "w", encoding="utf-8") as f:
        json.dump(graph_data, f, indent=2, ensure_ascii=False)
    st.toast("💾 Graph saved successfully!", icon="💾")


def log_merge(old_node, new_node):
    """Log manual merges for traceability."""
    with open(MERGE_LOG, "a", encoding="utf-8") as log:
        log.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | {old_node} → {new_node}\n")


def merge_nodes(graph_data, old_node, new_node):
    """Merge one node into another (manual QA)."""
    if old_node not in graph_data["nodes"] or new_node not in graph_data["nodes"]:
        st.error("One or both selected nodes do not exist in the graph.")
        return graph_data, False

    old_data = graph_data["nodes"][old_node]
    new_data = graph_data["nodes"][new_node]

    # Ensure properties exist
    old_props = old_data.get("properties", {})
    new_props = new_data.get("properties", {})

    # Merge properties
    new_props.update(old_props)
    new_data["properties"] = new_props

    # Merge domain if missing
    if not new_data.get("domain") and old_data.get("domain"):
        new_data["domain"] = old_data["domain"]

    # Redirect edges
    for edge in graph_data["edges"]:
        if edge["source"] == old_node:
            edge["source"] = new_node
        if edge["target"] == old_node:
            edge["target"] = new_node

    # Remove duplicate node
    del graph_data["nodes"][old_node]

    # Log and notify
    log_merge(old_node, new_node)
    st.success(f"✅ Merged '{old_node}' into '{new_node}' successfully.")
    return graph_data, True


def draw_graph(graph, show_labels=True):
    """Generate Pyvis HTML graph visualization."""
    net = Network(
        height="700px",
        width="100%",
        bgcolor="#0e1117",
        font_color="white",
        directed=True
    )
    net.barnes_hut(gravity=-20000, central_gravity=0.3, spring_length=150, spring_strength=0.02)

    for node, props in graph.nodes(data=True):
        title = f"<b>{node}</b><br>{props.get('definition', '')}<br><i>{props.get('domain', '')}</i>"
        net.add_node(node, label=node, title=title, group=props.get("domain", "Unknown"))

    for src, tgt, rel in graph.edges(data=True):
        net.add_edge(src, tgt, title=rel["type"], label=rel["type"] if show_labels else "")

    return net


# ==============================
# --- SIDEBAR FILTERS ---
# ==============================
st.sidebar.header("🔍 Search & Filter")

search_query = st.sidebar.text_input("Search for entity name or domain:")
selected_domain = st.sidebar.selectbox(
    "Filter by domain",
    ["All"] + sorted({props.get("domain", "Unknown") for _, props in data["nodes"].items()})
)
show_relations = st.sidebar.checkbox("Show relation labels", value=True)

# ==============================
# --- FILTER GRAPH ---
# ==============================
filtered_nodes = []
for node, props in G.nodes(data=True):
    if (
        (not search_query or search_query.lower() in node.lower() or search_query.lower() in props.get("definition", "").lower())
        and (selected_domain == "All" or props.get("domain", "") == selected_domain)
    ):
        filtered_nodes.append(node)

H = G.subgraph(filtered_nodes).copy()

# ==============================
# --- GRAPH VISUALIZATION ---
# ==============================
net = draw_graph(H, show_labels=show_relations)

with tempfile.NamedTemporaryFile(delete=False, suffix=".html") as tmp:
    net.save_graph(tmp.name)
    html_path = tmp.name

st.components.v1.html(open(html_path, "r", encoding="utf-8").read(), height=750)

# ==============================
# --- NODE DETAILS ---
# ==============================
if filtered_nodes:
    st.sidebar.subheader("🧩 Node Details")
    selected_node = st.sidebar.selectbox("Select a node to inspect:", filtered_nodes)
    props = G.nodes[selected_node]
    st.sidebar.markdown(f"**Entity:** {selected_node}")
    st.sidebar.markdown(f"**Domain:** {props.get('domain', 'N/A')}")
    st.sidebar.markdown(f"**Definition:** {props.get('definition', 'N/A')}")
    st.sidebar.markdown(f"**Description:** {props.get('description', 'N/A')}")

    if props.get("properties"):
        st.sidebar.markdown("**Properties:**")
        for key, value in props["properties"].items():
            st.sidebar.markdown(f"- **{key}:** {value}")

# ==============================
# --- MANUAL MERGE QA ---
# ==============================
st.sidebar.markdown("---")
st.sidebar.subheader("🧠 Manual Merge QA")

with st.sidebar.expander("Merge Duplicate or Similar Nodes", expanded=False):
    # Use only existing nodes from data
    all_nodes = sorted(list(data["nodes"].keys()))

    node_to_merge = st.selectbox(
        "Merge this node (old/duplicate):",
        [""] + all_nodes,
        key="old_merge"
    )

    node_target = st.selectbox(
        "Into this node (canonical):",
        [""] + all_nodes,
        key="new_merge"
    )

    if st.button("🔄 Merge Nodes"):
        if node_to_merge and node_target and node_to_merge != node_target:
            merged_graph, merged = merge_nodes(data, node_to_merge, node_target)
            if merged:
                save_graph(merged_graph)
                st.cache_data.clear()
                st.rerun()
        else:
            st.warning("Please select two *different* nodes to merge.")

# Optional: Manual refresh
if st.sidebar.button("🔁 Refresh Node List"):
    st.cache_data.clear()
    st.rerun()

# ==============================
# --- FLASHCARD REVIEW ---
# ==============================
st.sidebar.markdown("---")
st.sidebar.subheader("🃏 Flashcard Review")

with st.sidebar.expander("Start Flashcard Session", expanded=False):
    flashcards_file = Path("flashcards.json")

    if not flashcards_file.exists():
        st.warning("Flashcards not generated yet. Run generate_flashcards.py first.")
    else:
        with open(flashcards_file, "r", encoding="utf-8") as f:
            flashcards = json.load(f)

        domain_filter = st.selectbox(
            "Filter by domain (optional):",
            ["All"] + sorted({card["front"].split('📘 Domain: ')[-1] for card in flashcards})
        )

        if domain_filter != "All":
            flashcards = [c for c in flashcards if domain_filter in c["front"]]

        if not flashcards:
            st.info("No flashcards found for the selected domain.")
        else:
            card = random.choice(flashcards)
            st.markdown(f"### {card['front']}")
            if st.button("🔁 Show Answer"):
                st.markdown(card["back"])

# ==============================
# --- GRAPH ANALYTICS SUMMARY ---
# ==============================
st.sidebar.markdown("---")
st.sidebar.subheader("🧮 Graph Analytics & Summary")

with st.sidebar.expander("View Structural Summary", expanded=False):
    if st.button("📊 Generate Structural Summary"):
        with st.spinner("Analyzing graph structure..."):
            try:
                summary_structural = structural_summary(GRAPH_FILE)
                st.success("✅ Structural Summary Generated!")
                st.json(summary_structural)
            except Exception as e:
                st.error(f"Error while analyzing: {e}")

    st.caption("Shows central concepts, community clusters, and bridge nodes.")
```

## 📁 `generate_flashcard.py`

```python
import json
from pathlib import Path

GRAPH_FILE = "merged_graph.json"
FLASHCARDS_FILE = "flashcards.json"

def generate_flashcards(graph_path, output_path):
    with open(graph_path, "r", encoding="utf-8") as f:
        graph = json.load(f)

    flashcards = []

    for entity, props in graph["nodes"].items():
        # Skip placeholder nodes
        if props.get("definition", "N/A") == "N/A" and props.get("description", "N/A") == "N/A":
            continue

        domain = props.get("domain", "General")
        definition = props.get("definition", "No definition available.")
        description = props.get("description", "")
        properties = props.get("properties", {})

        # Combine key facts
        facts = []
        for k, v in properties.items():
            value = ", ".join(v) if isinstance(v, list) else v
            facts.append(f"**{k}:** {value}")

        flashcard = {
            "front": f"🧩 {entity}\n📘 Domain: {domain}",
            "back": f"**Definition:** {definition}\n\n**Description:** {description}\n\n" + "\n".join(facts)
        }

        flashcards.append(flashcard)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(flashcards, f, indent=2, ensure_ascii=False)

    print(f"✅ Generated {len(flashcards)} flashcards → {output_path}")

if __name__ == "__main__":
    if not Path(GRAPH_FILE).exists():
        print("❌ merged_graph.json not found. Please run build_graph.py first.")
    else:
        generate_flashcards(GRAPH_FILE, FLASHCARDS_FILE)
```

## 📁 `merge_log.txt`

```
2025-11-04 11:56:34 | Structure from Motion (SfM) → Structure-from-Motion (SfM)
2025-11-06 21:07:13 | Bag-of-Words → Bag-of-Words (BoW) Representation
2025-11-06 21:07:42 | Binary Image → Binary Image Analysis Pipeline
2025-11-06 21:12:31 | Local Binary Patterns → Local Binary Patterns (LBP)
2025-11-06 21:13:33 | Lucas-Kanade Method → Lucas–Kanade Optical Flow
2025-11-06 21:15:23 | Pinhole Camera Model → Pinhole Model
2025-11-06 21:16:09 | RANSAC → Random Sample Consensus (RANSAC)
2025-11-06 21:18:45 | Structure-from-Motion (SfM) → Structure from Motion
2025-11-06 21:19:37 | Structural Texture Analysis → Statistical Texture Analysis
2025-11-10 17:13:41 | Critical Cone ($$ \mathcal{C}(x^*, \lambda^*) $$) → Critical Cone ($\mathcal{C}(x^{*},\lambda^{*})$)
2025-11-10 17:13:54 | Bisection Method → Bisection Method (Step Length)
2025-11-10 17:14:09 | Duality Theory (Convex) → Duality Theory (Convex Optimization)
Merged Missing at Random → Missing at Random (MAR)
Merged Missing Not at Random → Missing Not at Random (MNAR)
Merged Missing Completely at Random → Missing Completely at Random (MCAR)
Merged Randomized Controlled Trial → Randomized Controlled Trial (RCT)
Merged Discrete Fourier Transform → Discrete Fourier Transform (DFT)
Merged Fast Fourier Transform → Fast Fourier Transform (FFT)
Merged Hessenberg Reduction → Hessenberg Matrix
Merged Hessenberg Form → Hessenberg Matrix
Merged Givens Rotation → Householder Reflection
Merged QR Decomposition → QR Algorithm
Merged QR Factorisation → QR Algorithm
Merged QR Factorization → QR Algorithm
Merged Inverse Iteration → Eigenvalue Problem
Merged Twiddle Factors → Fast Fourier Transform (FFT)
Merged Conjugate Gradient → Conjugate Gradient Method
Merged PCG → Conjugate Gradient Method
Merged Krylov Subspace Methods → Krylov Subspace
Merged Search Directions (in CG) → Conjugate Gradient Method
Merged Eigenvalue → Eigenvalue Problem
Merged Eigenvalue Problems → Eigenvalue Problem
Merged Eigenvalue Spectrum → Eigenvalue Problem
Merged Eigenvalues → Eigenvalue Problem
Merged Eigenvectors → Eigenvalue Problem
Merged Eigenvalue Estimate ˆμ → Eigenvalue Problem
Merged Vector Subspace → Matrix Subspace
Merged Subspaces V1 V2 → Matrix Subspace
Merged Subspace Decomposition → Matrix Subspace
Merged Newton's Iteration → Newton's Iteration for Square Root
Merged Newton's Method → Newton's Iteration for Square Root
Merged Similarity Transformation → Schur Triangulation
Merged Schur Decomposition → Schur Triangulation
Merged Schur Form → Schur Triangulation
Merged Schur Complement → LU Factorization
Merged Sylvester Equation Solution → Sylvester Equation
Merged Lyapunov Equation → Sylvester Equation
Merged Discrete Wavelet Transform → Discrete Wavelet Transform (DWT)
Merged Maximum Likelihood Estimation → Maximum Likelihood Estimation (MLE)
Merged Missing Completely at Random → Missing Completely at Random (MCAR)
Merged Missing at Random → Missing at Random (MAR)
Merged GDPR → General Data Protection Regulation (GDPR)
Merged Missing Not at Random → Missing Not at Random (MNAR)
Merged Principal Component Analysis → Principal Component Analysis (PCA)
Merged SRSWOR → Simple Random Sampling Without Replacement (SRSWOR)
Merged SRSWR → Simple Random Sampling With Replacement (SRSWR)
Merged F1-score → F1 Score
Merged SMOTE → Synthetic Minority Oversampling Technique (SMOTE)
Merged Z-Score → Z-Score (Statistical)
Merged Data Preprocessing → Data Pre-processing
Merged Principal Component Analysis → Principal Component Analysis (PCA)
Merged Randomized Controlled Trial → Randomized Controlled Trial (RCT)
Merged Data Normalization → Normalization
Merged Missing Completely at Random → Missing Completely at Random (MCAR)
Merged SRSWR → Simple Random Sampling With Replacement (SRSWR)
Merged SRSWOR → Simple Random Sampling Without Replacement (SRSWOR)
Merged Discrete Wavelet Transform → Discrete Wavelet Transform (DWT)
Merged Discrete Fourier Transform → Discrete Fourier Transform (DFT)
Merged Fast Fourier Transform → Fast Fourier Transform (FFT)
Merged Conjugate Gradient → Conjugate Gradient Method
Merged GMRES Least Squares → GMRES
Merged Inner Product Space → Inner Product
Merged Dot Product → Inner Product
Merged Matrix Functions → Matrix Function
Merged Preconditioner → Preconditioning
Merged Sylvester Equation Solution → Sylvester Equation
Merged Incomplete LU → Incomplete LU Factorization
Merged Λ(A) → Spectrum Λ(A)
Merged Spectrum → Spectrum Λ(A)
Merged Eigenvalue Spectrum → Spectrum Λ(A)
Merged Incomplete LU → Incomplete LU Factorization
Merged Hessenberg Form → Hessenberg Matrix
Merged Gram-Schmidt Process → Gram-Schmidt Orthogonalization
Merged Fast Fourier Transform → Fast Fourier Transform (FFT)
Merged Factorization Algorithms → Matrix Factorization
Merged Euclidean Norm → Operator Norm
Merged Eigenvalues → Eigenvalue Problem
Merged Eigenvalue Problems → Eigenvalue Problem
Merged Eigenvalue → Eigenvalue Problem
Merged Dot Product → Inner Product
Merged Discrete Fourier Transform → Discrete Fourier Transform (DFT)
Merged PCG → Preconditioned Conjugate Gradient
Merged Positive Definite A (for principal) → Positive Definite Matrix
Merged Positive Definiteness → Positive Definite Matrix
Merged Preconditioner → Preconditioning
Merged Preconditioning (clustering eigenvalues) → Preconditioning
Merged Range R(P) → Range of Projection
Merged SPD Matrices → Positive Definite Matrix
Merged Schur Decomposition → Schur Triangulation
Merged Schur Form → Schur Triangulation
Merged Approximate Inverse → Sparse Approximate Inverse
Merged A⁻¹ → Inv(V)
Merged Conjugate Gradient → Conjugate Gradient Method
Merged Direct Factorization → Matrix Factorization
Merged Standard Eigenvalue Problem → Eigenvalue Problem
Merged Matrix Factoring → Matrix Factorization
Merged Matrix Functions → Matrix Function
Merged sqrt(A) → Matrix Square Root
Merged Newton's Iteration → Newton's Iteration for Square Root
Merged Norm → Operator Norm
Merged M^{-1} A x = M^{-1} b → Preconditioning
```

## 📁 `merge_manual_nodes.py`

```python
import json
from datetime import datetime

GRAPH_FILE = "merged_graph.json"
MERGE_LOG = "merge_log.txt"

def load_graph(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_graph(graph, path):
    graph["metadata"]["last_modified"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(graph, f, indent=2, ensure_ascii=False)

def log_merge(old_node, new_node):
    with open(MERGE_LOG, "a", encoding="utf-8") as log:
        log.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | {old_node} → {new_node}\n")

def merge_nodes(graph, old_node, new_node):
    """Merge old_node into new_node and update edges."""
    if old_node not in graph["nodes"]:
        print(f"⚠️ '{old_node}' not found in graph.")
        return graph
    if new_node not in graph["nodes"]:
        print(f"⚠️ '{new_node}' not found in graph.")
        return graph

    old_data = graph["nodes"][old_node]
    new_data = graph["nodes"][new_node]

    # Merge properties
    new_data["properties"].update(old_data.get("properties", {}))
    if not new_data.get("domain") and old_data.get("domain"):
        new_data["domain"] = old_data["domain"]

    # Redirect edges
    for edge in graph["edges"]:
        if edge["source"] == old_node:
            edge["source"] = new_node
        if edge["target"] == old_node:
            edge["target"] = new_node

    # Remove duplicate node
    del graph["nodes"][old_node]

    log_merge(old_node, new_node)
    print(f"✅ Merged '{old_node}' → '{new_node}' successfully.")
    return graph


if __name__ == "__main__":
    graph = load_graph(GRAPH_FILE)
    print(f"📦 Loaded graph with {len(graph['nodes'])} nodes and {len(graph['edges'])} edges.\n")

    while True:
        print("\n--- Manual Merge Utility ---")
        old_node = input("Enter the node to merge (old/duplicate name): ").strip()
        if not old_node:
            print("🚪 Exiting merge utility.")
            break
        new_node = input("Enter the target node (canonical name): ").strip()

        graph = merge_nodes(graph, old_node, new_node)

        save_graph(graph, GRAPH_FILE)
        print(f"💾 Graph saved. ({len(graph['nodes'])} nodes total)\n")
```

## 📁 `merging.py`

```python
import json
import os
from datetime import datetime

# --- CONFIG ---
INPUT_FOLDER = "json_nodes"
OUTPUT_FILE = "merged_graph.json"


# --- STEP 1: Load all JSON files ---
def load_json_nodes(folder):
    json_list = []
    for file in os.listdir(folder):
        if file.endswith(".json"):
            path = os.path.join(folder, file)
            try:
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    # Accept both single-entity and full-graph structures
                    if "nodes" in data and "edges" in data:
                        json_list.append(data)  # graph-style (optimization.json)
                    elif isinstance(data, list):
                        json_list.extend(data)  # list of entities
                    else:
                        json_list.append(data)  # single entity (FFT)
            except Exception as e:
                print(f"⚠️ Error loading {file}: {e}")
    return json_list


# --- STEP 2: Merge nodes and edges ---
def merge_graph(json_list):
    graph = {"nodes": {}, "edges": []}

    for entry in json_list:
        # Case 1: Graph-type JSON (optimization.json)
        if "nodes" in entry and "edges" in entry:
            for name, node in entry["nodes"].items():
                if name not in graph["nodes"]:
                    graph["nodes"][name] = node
            for edge in entry["edges"]:
                if edge not in graph["edges"]:
                    graph["edges"].append(edge)

        # Case 2: Entity-based JSON (FFT)
        elif "entity" in entry:
            entity = entry["entity"]
            if entity not in graph["nodes"]:
                graph["nodes"][entity] = {
                    "type": entry.get("type", "Concept"),
                    "domain": entry.get("domain", ""),
                    "definition": entry.get("definition", ""),
                    "description": entry.get("description", ""),
                    "properties": entry.get("properties", {}),
                    "metadata": entry.get("metadata", {}),
                }
            else:
                graph["nodes"][entity]["properties"].update(entry.get("properties", {}))

            # Add relations as edges
            for rel in entry.get("relations", []):
                edge = {"source": entity, "type": rel["type"], "target": rel["target"]}
                if edge not in graph["edges"]:
                    graph["edges"].append(edge)
    return graph


# --- STEP 3: Normalize duplicates ---
def normalize_nodes(graph):
    normalized_map = {}
    renamed_count = 0

    for node_name in list(graph["nodes"].keys()):
        normalized = node_name.strip().lower()
        if normalized in normalized_map:
            existing_name = normalized_map[normalized]
            existing_node = graph["nodes"][existing_name]
            new_node = graph["nodes"][node_name]

            existing_node["properties"].update(new_node.get("properties", {}))
            if not existing_node.get("domain") and new_node.get("domain"):
                existing_node["domain"] = new_node["domain"]

            # Repoint edges
            for edge in graph["edges"]:
                if edge["source"] == node_name:
                    edge["source"] = existing_name
                if edge["target"] == node_name:
                    edge["target"] = existing_name

            del graph["nodes"][node_name]
            renamed_count += 1
        else:
            normalized_map[normalized] = node_name

    print(f"🧩 Normalized {renamed_count} duplicate nodes (case/spacing).")
    return graph


# --- STEP 4: Save unified graph ---
def save_graph(graph, path):
    graph["metadata"] = {
        "last_built": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "node_count": len(graph["nodes"]),
        "edge_count": len(graph["edges"])
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(graph, f, indent=2, ensure_ascii=False)
    print(f"✅ Merged graph saved to {path}")


# --- MAIN RUNNER ---
if __name__ == "__main__":
    print("🔍 Loading JSON knowledge nodes...")
    json_list = load_json_nodes(INPUT_FOLDER)
    print(f"📦 Loaded {len(json_list)} files.")

    print("🔗 Merging into unified graph...")
    merged_graph = merge_graph(json_list)

    print("🧠 Normalizing and fixing duplicates...")
    merged_graph = normalize_nodes(merged_graph)

    print("💾 Saving result...")
    save_graph(merged_graph, OUTPUT_FILE)

    print("🌐 Done! Knowledge graph now has:")
    print(f"   • {len(merged_graph['nodes'])} nodes")
    print(f"   • {len(merged_graph['edges'])} edges")
```

## 📁 `pages/0_Global_Narrative.py`

```python
# pages/4_Global_Narrative.py
import streamlit as st
import json
from pathlib import Path
import networkx as nx
import itertools
import pandas as pd
from datetime import datetime

# Try to import Louvain (python-louvain)
try:
    import community as community_louvain
    _LOUVAIN_AVAILABLE = True
except Exception:
    _LOUVAIN_AVAILABLE = False

st.set_page_config(page_title="📖 Global Narrative", layout="wide")
st.title("📖 Global Narrative — Auto-generated Chapter Overviews")

BASE_DIR = Path(__file__).resolve().parents[1]
GRAPH_FILE = BASE_DIR / "merged_graph.json"

if not GRAPH_FILE.exists():
    st.error(f"merged_graph.json not found at: {GRAPH_FILE}")
    st.stop()

with open(GRAPH_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

# Build directed graph
G = nx.DiGraph()
for node_name, props in data.get("nodes", {}).items():
    G.add_node(node_name, **props)
for edge in data.get("edges", []):
    s = edge.get("source")
    t = edge.get("target")
    if s and t:
        G.add_edge(s, t, type=edge.get("type", "related_to"))

if G.number_of_nodes() == 0:
    st.warning("Graph is empty.")
    st.stop()

# Sidebar options
st.sidebar.header("Options")
algo_options = []
if _LOUVAIN_AVAILABLE:
    algo_options.append("Louvain Modularity (recommended)")
algo_options += ["Greedy Modularity", "Label Propagation", "Girvan-Newman (edge betweenness)"]
algorithm = st.sidebar.selectbox("Clustering algorithm", algo_options)
max_chapters = st.sidebar.slider("Max chapters to produce/display", 1, 50, 12)
include_examples = st.sidebar.checkbox("Include short chapter examples (from definitions)", True)
compute_centrality = st.sidebar.checkbox("Compute centralities (degree & pagerank)", True)
gn_levels = st.sidebar.slider("Girvan-Newman levels (if used)", 1, 3, 1)

st.info("This page produces a narrative summary of the graph: chapter titles, descriptions, recommended learning order, and a downloadable Markdown.")

# --- helper clustering functions (streamlit-caching safe naming) ---
@st.cache_data(ttl=3600)
def _run_louvain(_graph):
    partition = community_louvain.best_partition(_graph.to_undirected())
    clusters = {}
    for n, com in partition.items():
        clusters.setdefault(com, []).append(n)
    return {k: sorted(v) for k, v in clusters.items()}

@st.cache_data(ttl=3600)
def _run_greedy(_graph):
    und = _graph.to_undirected()
    comms = list(nx.algorithms.community.greedy_modularity_communities(und))
    return {i: sorted(list(c)) for i, c in enumerate(comms)}

@st.cache_data(ttl=3600)
def _run_label_prop(_graph):
    und = _graph.to_undirected()
    comms = list(nx.algorithms.community.label_propagation_communities(und))
    return {i: sorted(list(c)) for i, c in enumerate(comms)}

@st.cache_data(ttl=3600)
def _run_girvan(_graph, _levels=1):
    und = _graph.to_undirected()
    comp = nx.algorithms.community.girvan_newman(und)
    limited = list(itertools.islice(comp, _levels))
    if not limited:
        return {}
    partition = limited[-1]
    return {i: sorted(list(c)) for i, c in enumerate(partition)}

# run selected clustering
with st.spinner("Running clustering..."):
    try:
        if algorithm.startswith("Louvain"):
            if not _LOUVAIN_AVAILABLE:
                st.error("Louvain not installed. Choose another algorithm.")
                st.stop()
            clusters = _run_louvain(G)
        elif algorithm == "Greedy Modularity":
            clusters = _run_greedy(G)
        elif algorithm == "Label Propagation":
            clusters = _run_label_prop(G)
        elif algorithm.startswith("Girvan-Newman"):
            clusters = _run_girvan(G, _levels=gn_levels)
        else:
            st.error("Unknown algorithm selected")
            st.stop()
    except Exception as e:
        st.error(f"Clustering error: {e}")
        st.stop()

if not clusters:
    st.warning("No clusters found.")
    st.stop()

# compute centralities
pagerank = {}
deg = dict(G.degree())
if compute_centrality:
    try:
        pagerank = nx.pagerank(G.to_undirected())
    except Exception:
        pagerank = {n: 0.0 for n in G.nodes()}

# prepare cluster summaries
def cluster_score_and_title(members):
    # score by average degree + pagerank
    avg_deg = sum(deg.get(m, 0) for m in members) / (len(members) or 1)
    avg_pr = sum(pagerank.get(m, 0.0) for m in members) / (len(members) or 1)
    # pick title candidate: highest degree then pagerank
    sorted_members = sorted(members, key=lambda n: (-deg.get(n, 0), -pagerank.get(n, 0)))
    title = sorted_members[0] if sorted_members else "Untitled"
    return (avg_deg + avg_pr), title, sorted_members

cluster_infos = []
for cid, members in clusters.items():
    score, title, sorted_members = cluster_score_and_title(members)
    cluster_infos.append({
        "cluster_id": cid,
        "members": members,
        "size": len(members),
        "score": score,
        "title": title,
        "top_members": sorted_members[:8]
    })

# sort clusters by size (or score)
cluster_infos_sorted = sorted(cluster_infos, key=lambda x: (-x["size"], -x["score"]))
cluster_infos_sorted = cluster_infos_sorted[:max_chapters]

# build inter-cluster edges (counts) to estimate flow for learning order
cluster_map = {}
for info in cluster_infos_sorted:
    for m in info["members"]:
        cluster_map[m] = info["cluster_id"]

inter_cluster_counts = {}
for u, v in G.edges():
    cu = cluster_map.get(u)
    cv = cluster_map.get(v)
    if cu is not None and cv is not None and cu != cv:
        inter_cluster_counts[(cu, cv)] = inter_cluster_counts.get((cu, cv), 0) + 1

# estimate learning order by cluster "importance" and outgoing edges
def estimate_learning_order(cluster_infos_sorted):
    # simple heuristic: clusters with many incoming edges are prerequisites
    incoming = {info["cluster_id"]: 0 for info in cluster_infos_sorted}
    outgoing = {info["cluster_id"]: 0 for info in cluster_infos_sorted}
    for (a, b), cnt in inter_cluster_counts.items():
        if a in incoming:
            outgoing[a] += cnt
        if b in incoming:
            incoming[b] += cnt
    # compute score: high incoming -> learned earlier, high outgoing -> foundations
    order_scores = []
    for info in cluster_infos_sorted:
        cid = info["cluster_id"]
        s = outgoing.get(cid, 0) - incoming.get(cid, 0)  # positive => foundational
        order_scores.append((cid, s))
    # sort descending s (foundational first)
    ordered = [cid for cid, _ in sorted(order_scores, key=lambda x: -x[1])]
    return ordered

learning_order_cluster_ids = estimate_learning_order(cluster_infos_sorted)

# generate human-readable chapter narratives
def make_chapter_paragraph(info):
    title = info["title"]
    size = info["size"]
    top_members = info["top_members"]
    members = info["members"]
    # gather short definitions for examples
    examples = []
    if include_examples:
        for m in top_members[:3]:
            d = G.nodes.get(m, {}).get("definition") or G.nodes.get(m, {}).get("description") or ""
            if d:
                # just first sentence-ish
                examples.append(f"**{m}** — {d.split('. ')[0].strip()}.")
    # compose paragraph
    para_lines = []
    para_lines.append(f"### Chapter {info['cluster_id'] + 1}: {title}")
    para_lines.append(f"- **Summary:** This chapter groups **{size}** closely related concepts centered on *{title}*.")
    para_lines.append(f"- **Core ideas:** {', '.join(top_members[:6])}.")
    if examples:
        para_lines.append(f"- **Short examples / definitions:**")
        for e in examples:
            para_lines.append(f"  - {e}")
    # identify bridging clusters (neighbors)
    neighbors = set()
    for m in members:
        for _, v in G.out_edges(m):
            cid_v = cluster_map.get(v)
            if cid_v is not None and cid_v != info["cluster_id"]:
                neighbors.add(cid_v)
    if neighbors:
        neighbor_list = ", ".join([f"Chapter {n+1}" for n in sorted(neighbors)])
        para_lines.append(f"- **Connected chapters:** {neighbor_list}.")
    return "\n".join(para_lines)

# build full narrative
narrative_lines = []
narrative_lines.append(f"# Global Knowledge Graph Narrative\n*Generated: {datetime.utcnow().isoformat()} UTC*\n")
narrative_lines.append("## Executive Summary\nThis narrative summarizes the main chapters discovered across the knowledge graph, highlights core concepts for each chapter, and suggests a recommended learning order based on inter-chapter dependencies and centrality.\n")

# top central concepts global
if compute_centrality:
    # degree/top-k
    top_by_degree = sorted(deg.items(), key=lambda x: -x[1])[:8]
    narrative_lines.append("### Core Concepts (Global)\n")
    narrative_lines.append("The most central concepts across the entire graph are: " + ", ".join([n for n, _ in top_by_degree]) + ".\n")

# chapters
narrative_lines.append("## Chapters\n")
for info in cluster_infos_sorted:
    narrative_lines.append(make_chapter_paragraph(info))
    narrative_lines.append("")  # spacer

# recommended learning order
narrative_lines.append("## Recommended Learning Order (High-level)\n")
ordered_chapters = learning_order_cluster_ids
if ordered_chapters:
    readable_order = " → ".join([f"Chapter {cid+1} ({next((i['title'] for i in cluster_infos_sorted if i['cluster_id']==cid), 'Unknown')})" for cid in ordered_chapters])
    narrative_lines.append(readable_order)
else:
    narrative_lines.append("No inter-chapter flow detected.")

# cross-chapter bridges
narrative_lines.append("\n## Cross-chapter Bridges\n")
if inter_cluster_counts:
    # show top bridges
    sorted_bridges = sorted(inter_cluster_counts.items(), key=lambda x: -x[1])[:12]
    for (a, b), cnt in sorted_bridges:
        narrative_lines.append(f"- Chapter {a+1} → Chapter {b+1} (edges: {cnt})")
else:
    narrative_lines.append("No strong bridges detected between chapters.")

# finalize narrative string
full_narrative_md = "\n".join(narrative_lines)

# UI: show narrative in page
st.header("Auto-generated Narrative")
st.markdown(full_narrative_md, unsafe_allow_html=True)

# offer per-chapter quick view table
st.markdown("---")
st.subheader("Chapter Index (quick view)")
index_rows = []
for info in cluster_infos_sorted:
    index_rows.append({
        "chapter": info["cluster_id"] + 1,
        "title": info["title"],
        "size": info["size"],
        "top_members": "; ".join(info["top_members"][:6])
    })
st.dataframe(pd.DataFrame(index_rows), use_container_width=True)

# download buttons
st.markdown("---")
st.subheader("Download Narrative / Data")
st.download_button("⬇️ Download Narrative (Markdown)", data=full_narrative_md, file_name="global_narrative.md", mime="text/markdown")
clusters_json = json.dumps({info["cluster_id"]: info for info in cluster_infos_sorted}, indent=2, ensure_ascii=False)
st.download_button("⬇️ Download Cluster Metadata (JSON)", data=clusters_json, file_name="clusters_metadata.json", mime="application/json")

st.info("Tip: Review clusters in the Node Cleanup page to fix ghost/incomplete nodes, then re-run clustering and re-generate the narrative for cleaner chapter descriptions.")
```

## 📁 `pages/1_Global.py`

```python
# ==============================================
# pages/3_Global_Overview.py
# ==============================================
import streamlit as st
import json
from pathlib import Path
import networkx as nx
import pandas as pd
import itertools

# Try importing Louvain modularity algorithm
try:
    import community as community_louvain   # package name: python-louvain
    _LOUVAIN_AVAILABLE = True
except Exception:
    _LOUVAIN_AVAILABLE = False

# ==============================================
# Streamlit Configuration
# ==============================================
st.set_page_config(page_title="🌐 Global Topic Overview", layout="wide")
st.title("🌐 Global Topic Overview — Chapters, Clusters & Curriculum")

# ==============================================
# Load merged_graph.json
# ==============================================
BASE_DIR = Path(__file__).resolve().parents[1]
GRAPH_FILE = BASE_DIR / "merged_graph.json"

if not GRAPH_FILE.exists():
    st.error(f"❌ merged_graph.json not found at: {GRAPH_FILE}")
    st.stop()

with open(GRAPH_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

# Build NetworkX graph
G = nx.DiGraph()
for node_name, props in data.get("nodes", {}).items():
    G.add_node(node_name, **props)

for edge in data.get("edges", []):
    src = edge.get("source")
    tgt = edge.get("target")
    rel = edge.get("type", "related_to")
    if src and tgt:
        G.add_edge(src, tgt, type=rel)

# ==============================================
# Sidebar Options
# ==============================================
st.sidebar.header("⚙️ Options")

algo = st.sidebar.selectbox(
    "Clustering Algorithm",
    [
        "Louvain Modularity (recommended)" if _LOUVAIN_AVAILABLE else "Louvain (missing)",
        "Greedy Modularity",
        "Label Propagation",
        "Girvan-Newman (edge betweenness)"
    ]
)

max_clusters_to_show = st.sidebar.slider("How many clusters to display:", 1, 40, 12)
gn_levels = st.sidebar.slider("Girvan–Newman Levels", 1, 4, 1)
show_visual = st.sidebar.checkbox("Show PyVis Visualization", True)
compute_centrality = st.sidebar.checkbox("Compute Centrality Scores", True)

# ==============================================
# Cached Helper Functions (Streamlit-Safe)
# ==============================================

@st.cache_data(ttl=3600)
def run_louvain(_graph):
    if not _LOUVAIN_AVAILABLE:
        raise RuntimeError("python-louvain is not installed.")
    partition = community_louvain.best_partition(_graph.to_undirected())

    clusters = {}
    for node, com in partition.items():
        clusters.setdefault(com, []).append(node)

    # sort clusters
    return {cid: sorted(members) for cid, members in clusters.items()}


@st.cache_data(ttl=3600)
def run_greedy(_graph):
    und = _graph.to_undirected()
    comms = list(nx.algorithms.community.greedy_modularity_communities(und))
    return {i: sorted(list(c)) for i, c in enumerate(comms)}


@st.cache_data(ttl=3600)
def run_label_prop(_graph):
    und = _graph.to_undirected()
    comms = list(nx.algorithms.community.label_propagation_communities(und))
    return {i: sorted(list(c)) for i, c in enumerate(comms)}


@st.cache_data(ttl=3600)
def run_girvan_newman(_graph, _levels=1):
    und = _graph.to_undirected()
    comp = nx.algorithms.community.girvan_newman(und)
    limited = list(itertools.islice(comp, _levels))
    if not limited:
        return {}

    partition = limited[-1]
    return {i: sorted(list(c)) for i, c in enumerate(partition)}


def summarize_clusters(clusters, G, top_k=6):
    rows = []
    deg = dict(G.degree())

    try:
        pr = nx.pagerank(G.to_undirected())
    except Exception:
        pr = {n: 0 for n in G.nodes()}

    for cid, members in sorted(clusters.items(), key=lambda x: -len(x[1]))[:max_clusters_to_show]:
        ranked = sorted(members, key=lambda n: (-deg.get(n, 0), -pr.get(n, 0)))
        rows.append({
            "cluster_id": cid,
            "size": len(members),
            "top_members": "; ".join(ranked[:top_k])
        })

    return pd.DataFrame(rows)


def clusters_to_json(clusters, G):
    deg = dict(G.degree())
    exported = []
    for cid, members in clusters.items():
        exported.append({
            "cluster_id": cid,
            "size": len(members),
            "members": members,
            "top_members": sorted(members, key=lambda n: -deg.get(n, 0))[:10]
        })
    return json.dumps(exported, indent=2, ensure_ascii=False)

# ==============================================
# Run Selected Clustering Algorithm
# ==============================================
with st.spinner(f"Running {algo} clustering..."):
    try:
        if algo.startswith("Louvain"):
            clusters = run_louvain(G)
        elif algo == "Greedy Modularity":
            clusters = run_greedy(G)
        elif algo == "Label Propagation":
            clusters = run_label_prop(G)
        elif algo.startswith("Girvan-Newman"):
            clusters = run_girvan_newman(G, _levels=gn_levels)
        else:
            st.error("Unknown algorithm")
            st.stop()
    except Exception as e:
        st.error(f"Error running clustering algorithm: {e}")
        st.stop()

# ==============================================
# Display Cluster Summary
# ==============================================
st.subheader("🔎 Chapters (Clusters) Discovered")

num_clusters = len(clusters)
st.markdown(f"**Number of clusters:** `{num_clusters}`")

summary_df = summarize_clusters(clusters, G)
st.dataframe(summary_df, use_container_width=True)

# JSON download
st.download_button(
    "⬇️ Download Clusters (JSON)",
    data=clusters_to_json(clusters, G),
    file_name=f"clusters_{algo.replace(' ', '_')}.json",
    mime="application/json"
)

# ==============================================
# Detailed Per-Cluster View
# ==============================================
st.markdown("---")
st.subheader("📚 Detailed Cluster Inspection")

view_n = st.number_input(
    "Show details for top N clusters:",
    min_value=1, max_value=min(40, num_clusters), value=min(6, num_clusters)
)

deg = dict(G.degree())
try:
    pr = nx.pagerank(G.to_undirected())
except:
    pr = {}

for cid, members in sorted(clusters.items(), key=lambda x: -len(x[1]))[:view_n]:
    with st.expander(f"Cluster {cid} — size {len(members)}"):
        rows = []
        for n in members:
            props = G.nodes[n]
            rows.append({
                "node": n,
                "degree": deg.get(n, 0),
                "pagerank": round(pr.get(n, 0), 6),
                "domain": props.get("domain", "")
            })
        df = pd.DataFrame(rows).sort_values(["degree", "pagerank"], ascending=[False, False])
        st.dataframe(df, use_container_width=True)

# ==============================================
# Global Centralities
# ==============================================
st.markdown("---")
st.subheader("🏆 Global Centrality Rankings")

if compute_centrality:
    with st.spinner("Computing centralities..."):
        deg_sorted = sorted(deg.items(), key=lambda x: -x[1])[:20]

        try:
            pr_sorted = sorted(pr.items(), key=lambda x: -x[1])[:20]
        except:
            pr_sorted = []

        try:
            bc = nx.betweenness_centrality(G.to_undirected())
            bc_sorted = sorted(bc.items(), key=lambda x: -x[1])[:20]
        except:
            bc_sorted = []

    col1, col2, col3 = st.columns(3)
    col1.markdown("### 🔹 Degree Centrality")
    col1.dataframe(pd.DataFrame(deg_sorted, columns=["node", "degree"]).set_index("node"))

    col2.markdown("### 🔹 PageRank")
    if pr_sorted:
        col2.dataframe(pd.DataFrame(pr_sorted, columns=["node", "pagerank"]).set_index("node"))
    else:
        col2.info("PageRank unavailable.")

    col3.markdown("### 🔹 Betweenness Centrality")
    if bc_sorted:
        col3.dataframe(pd.DataFrame(bc_sorted, columns=["node", "betweenness"]).set_index("node"))
    else:
        col3.info("Betweenness unavailable or too expensive.")

# ==============================================
# Visualization
# ==============================================
if show_visual:
    st.markdown("---")
    st.subheader("🌐 Cluster Visualization")

    try:
        from pyvis.network import Network as PyVisNetwork

        net = PyVisNetwork(height="700px", width="100%", bgcolor="#0e1117", font_color="white")
        net.barnes_hut()

        # Palette
        palette = [
            "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd",
            "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22", "#17becf"
        ]

        # node -> cluster mapping
        node_map = {}
        for cid, members in clusters.items():
            for m in members:
                node_map[m] = cid

        # Add nodes
        for n in G.nodes():
            cid = node_map.get(n, -1)
            color = palette[cid % len(palette)] if cid >= 0 else "#cccccc"
            title = G.nodes[n].get("definition", "") or ""
            net.add_node(n, label=n, title=title, color=color)

        # Add edges
        for u, v, d in G.edges(data=True):
            net.add_edge(u, v, title=d.get("type", ""), arrows="to")

        # Render
        tmp = Path("tmp_cluster_view.html")
        net.save_graph(str(tmp))
        st.components.v1.html(tmp.read_text(), height=720)
        tmp.unlink(missing_ok=True)

    except Exception as e:
        st.error(f"Visualization error: {e}")

# ==============================================
# Notes
# ==============================================
st.markdown("---")
st.info("""
### How to interpret this page:
- **Clusters = Chapters**  
- Louvain → Best for topic structure  
- Greedy → Hierarchical clusters  
- Label Propagation → Broad fuzzy groups  
- Girvan–Newman → Sharp conceptual splits  
- Centrality shows the *core curriculum topics*  
- Visualization reveals how chapters connect  
""")
```

## 📁 `pages/2_Find_Connection.py`

```python
# ==============================================
# pages/1_Find_Connection.py
# ==============================================
import streamlit as st
import json
import networkx as nx
from pathlib import Path
from pyvis.network import Network
import os

# ==============================
# --- CONFIGURATION ---
# ==============================
BASE_DIR = Path(__file__).resolve().parent.parent  # project root
GRAPH_FILE = BASE_DIR / "merged_graph.json"

# ==============================
# --- PAGE SETTINGS ---
# ==============================
st.set_page_config(page_title="🔗 Find Connections", layout="wide")
st.title("🔗 Explore Relationships Between Two Nodes")

# ==============================
# --- LOAD GRAPH ---
# ==============================
if not GRAPH_FILE.exists():
    st.error(f"❌ merged_graph.json not found at: `{GRAPH_FILE}`")
    st.stop()

try:
    with open(GRAPH_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
except json.JSONDecodeError:
    st.error("⚠️ Failed to parse merged_graph.json — please check file integrity.")
    st.stop()

# Build NetworkX graph
G = nx.DiGraph()
for node_name, props in data["nodes"].items():
    G.add_node(node_name, **props)
for edge in data["edges"]:
    G.add_edge(edge["source"], edge["target"], type=edge.get("type", "related_to"))

# ==============================
# --- RELATION TRANSLATION ---
# ==============================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
data_file = os.path.join(BASE_DIR, "../json_nodes/01_data.json")

# Load data dynamically
import json
with open(data_file, "r") as f:
    data = json.load(f)

RELATION_TRANSLATIONS = {
    # Populate dictionary using data
}

# ==============================
# --- SIDEBAR SELECTION ---
# ==============================
st.sidebar.header("🎯 Connection Finder")

all_nodes = sorted(list(G.nodes))

source_node = st.sidebar.selectbox("Select Source Node:", all_nodes, key="source_node")
target_node = st.sidebar.selectbox("Select Target Node:", all_nodes, key="target_node")
max_depth = st.sidebar.slider("🔍 Maximum Path Length", min_value=1, max_value=15, value=6)

find_button = st.sidebar.button("🚀 Find Connection")

# ==============================
# --- PATHFINDING FUNCTIONS ---
# ==============================
def find_paths(G, source, target, cutoff=6):
    """Find all simple paths between source and target (up to cutoff)."""
    try:
        return list(nx.all_simple_paths(G, source=source, target=target, cutoff=cutoff))
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return []

def find_shortest_path_length(G, source, target):
    """Find minimum path length (fewest hops) between nodes."""
    try:
        return nx.shortest_path_length(G, source=source, target=target)
    except (nx.NetworkXNoPath, nx.NodeNotFound):
        return None

# ==============================
# --- VISUALIZATION FUNCTION ---
# ==============================
def visualize_path(G, path_nodes):
    """Generate PyVis visualization entirely in memory (no temp files)."""
    net = Network(height="700px", width="100%", bgcolor="#0e1117", font_color="white", directed=True)
    net.barnes_hut(gravity=-20000, central_gravity=0.3, spring_length=150, spring_strength=0.02)

    subgraph = G.subgraph(path_nodes).copy()

    for node, props in subgraph.nodes(data=True):
        if node == path_nodes[0]:
            color = "#00FFAA"
        elif node == path_nodes[-1]:
            color = "#00FFFF"
        else:
            color = "#FFD700"
        title = f"<b>{node}</b><br>{props.get('definition', '')}<br><i>{props.get('domain', '')}</i>"
        net.add_node(node, label=node, title=title, color=color, group=props.get("domain", "Unknown"))

    for src, tgt, rel in subgraph.edges(data=True):
        net.add_edge(src, tgt, title=rel["type"], label=rel["type"])

    # Render in-memory HTML
    html_str = net.generate_html()
    st.components.v1.html(html_str, height=750)

# ==============================
# --- MAIN EXECUTION ---
# ==============================
if find_button:
    if source_node == target_node:
        st.warning("Please select two *different* nodes.")
    else:
        min_length = find_shortest_path_length(G, source_node, target_node)
        if min_length is not None:
            st.info(f"📏 Minimum path length between '{source_node}' and '{target_node}': **{min_length} step(s)**")
        else:
            st.warning(f"⚠️ No direct or indirect path found between '{source_node}' and '{target_node}'.")

        paths = find_paths(G, source_node, target_node, cutoff=max_depth)
        if not paths:
            st.error(f"No connection found between '{source_node}' and '{target_node}' within depth {max_depth}.")
        else:
            st.success(f"✅ Found {len(paths)} connection path(s) within max depth {max_depth}.")
            for i, path in enumerate(paths[:3]):  # limit for readability
                st.markdown(f"### 🧭 Path {i+1}")
                st.markdown(f"**{' → '.join(path)}**")

                # --- Extract edge relations ---
                relations = []
                for j in range(len(path) - 1):
                    edge_data = G.get_edge_data(path[j], path[j + 1])
                    rel = edge_data["type"] if edge_data else "related_to"
                    relations.append(rel)

                # --- Narrative text ---
                narrative_parts = []
                for k in range(len(path) - 1):
                    narrative_parts.append(path[k])
                    readable_rel = RELATION_TRANSLATIONS.get(relations[k], relations[k])
                    narrative_parts.append(readable_rel)
                narrative_parts.append(path[-1])
                narrative_sentence = " ".join(narrative_parts)
                narrative_sentence = narrative_sentence[0].upper() + narrative_sentence[1:] + "."

                st.markdown("**🧩 Narrative Connection:**")
                st.write(narrative_sentence)

                rel_chain = " → ".join([f"({r})" for r in relations])
                st.caption(f"Relations: {rel_chain}")

                visualize_path(G, path)
```

## 📁 `pages/3_Learn_From_Node.py`

```python
# ==============================================
# pages/2_Learn_From_Node.py
# ==============================================
import streamlit as st
import json
import networkx as nx
from pathlib import Path
from pyvis.network import Network

# ==============================
# --- CONFIGURATION ---
# ==============================
BASE_DIR = Path(__file__).resolve().parent.parent
GRAPH_FILE = BASE_DIR / "merged_graph.json"

# ==============================
# --- PAGE SETTINGS ---
# ==============================
st.set_page_config(page_title="📘 Learn From Node", layout="wide")
st.title("📘 Learn From Any Node")

# ==============================
# --- LOAD GRAPH ---
# ==============================
if not GRAPH_FILE.exists():
    st.error(f"❌ merged_graph.json not found at: `{GRAPH_FILE}`")
    st.stop()

try:
    with open(GRAPH_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
except json.JSONDecodeError:
    st.error("⚠️ merged_graph.json is corrupted or unreadable.")
    st.stop()

# Build graph
G = nx.DiGraph()

# Add defined nodes from merged_graph.json
defined_nodes = set(data["nodes"].keys())

for node_name, props in data["nodes"].items():
    G.add_node(node_name, **props)

# Add edges → may create ghost nodes
for edge in data["edges"]:
    G.add_edge(edge["source"], edge["target"], type=edge.get("type", "related_to"))

# Identify ghost nodes (nodes created from edges only)
graph_nodes = set(G.nodes)
ghost_nodes = graph_nodes - defined_nodes

# ==============================
# --- RELATION TRANSLATION ---
# ==============================
RELATION_TRANSLATIONS = {
    "used_in": "is used in",
    "extends": "extends",
    "includes": "includes",
    "is_a_goal_of": "is a goal of",
    "follows": "follows",
    "leads_to": "leads to",
    "part_of": "is part of",
    "related_to": "is related to",
    "influences": "influences",
    "supports": "supports",
    "affects": "affects",
}

# ==============================
# --- SIDEBAR ---
# ==============================
st.sidebar.header("🧠 Learn From Node")
node_list = sorted(list(G.nodes))
selected_node = st.sidebar.selectbox("Select a node to explore:", node_list, index=0)

if not selected_node:
    st.stop()

# ==============================
# --- FETCH NODE PROPERTIES ---
# ==============================
props = G.nodes[selected_node]
incoming_edges = [(u, v, G[u][v]['type']) for u, v in G.in_edges(selected_node)]
outgoing_edges = [(u, v, G[u][v]['type']) for u, v in G.out_edges(selected_node)]

# ==============================
# --- NODE DETAILS ---
# ==============================
st.subheader(f"🔹 Concept: **{selected_node}**")

# Ghost node detection
if selected_node in ghost_nodes:
    st.warning("⚠️ This is an **incomplete ghost node** created because it appears in edges but is missing from the database.")
    node_type = "Ghost / Incomplete"
else:
    node_type = "Complete Node"

st.markdown(f"**Node Type:** `{node_type}`")

# Metadata fields (with safe fallback)
st.markdown(f"**Domain:** {props.get('domain', 'N/A') or 'N/A'}")
st.markdown(f"**Definition:** {props.get('definition', 'N/A') or 'N/A'}")
st.markdown(f"**Description:** {props.get('description', 'N/A') or 'N/A'}")

# Additional properties
if props.get("properties"):
    with st.expander("📦 Additional Properties", expanded=False):
        for key, value in props["properties"].items():
            st.markdown(f"- **{key}:** {value}")

# ==============================
# --- CONNECTIONS ---
# ==============================
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🔁 Incoming (Prerequisites)")
    if not incoming_edges:
        st.info("No incoming connections.")
    else:
        for u, v, rel in incoming_edges:
            readable = RELATION_TRANSLATIONS.get(rel, rel)
            st.markdown(f"- **{u}** → {selected_node} ({readable})")

with col2:
    st.markdown("### 🔀 Outgoing (Consequences)")
    if not outgoing_edges:
        st.info("No outgoing connections.")
    else:
        for u, v, rel in outgoing_edges:
            readable = RELATION_TRANSLATIONS.get(rel, rel)
            st.markdown(f"- {selected_node} → **{v}** ({readable})")

# ==============================
# --- LEARNING NARRATIVE ---
# ==============================
st.markdown("---")
st.subheader("🧩 Learning Narrative")

incoming_nodes = [u for u, _, _ in incoming_edges]
outgoing_nodes = [v for _, v, _ in outgoing_edges]

if not incoming_nodes and not outgoing_nodes:
    st.write("This node is isolated — no conceptual relationships found.")
else:
    narrative = []
    if incoming_nodes:
        narrative.append(f"**{selected_node}** is influenced by {', '.join(incoming_nodes)}.")
    if outgoing_nodes:
        narrative.append(f"It contributes to or leads to {', '.join(outgoing_nodes)}.")
    st.write(" ".join(narrative))

# ==============================
# --- LEARNING ORDER ---
# ==============================
st.markdown("---")
st.subheader("🎯 Recommended Learning Order")

st.markdown(f"**Before:** {', '.join(incoming_nodes) if incoming_nodes else '—'}")
st.markdown(f"**Now:** {selected_node}")
st.markdown(f"**After:** {', '.join(outgoing_nodes) if outgoing_nodes else '—'}")

# ==============================
# --- VISUALIZATION ---
# ==============================
st.markdown("---")
st.subheader("🌐 Concept Neighborhood")

def visualize_node_context(G, center, incoming, outgoing):
    net = Network(height="750px", width="100%", bgcolor="#0e1117", font_color="white", directed=True)
    net.barnes_hut()

    # Center
    net.add_node(center, color="#00FFFF", size=25)

    # Incoming (green)
    for u, v, rel in incoming:
        net.add_node(u, color="#32CD32")
        net.add_edge(u, v, label=rel)

    # Outgoing (orange)
    for u, v, rel in outgoing:
        net.add_node(v, color="#FFA500")
        net.add_edge(u, v, label=rel)

    html = net.generate_html()
    st.components.v1.html(html, height=750)

visualize_node_context(G, selected_node, incoming_edges, outgoing_edges)

# ==============================
# --- FOOTNOTE ---
# ==============================
st.markdown("---")
st.caption("💡 Ghost nodes come from edges that reference undefined entities. They should be reviewed and merged in the cleanup page.")
```

## 📁 `pages/4_Flashcards.py`

```python
import streamlit as st
import json
from pathlib import Path

# -------------------------------
# CONFIGURATION
# -------------------------------
BASE_DIR = Path(__file__).resolve().parents[1]
FLASHCARDS_FILE = BASE_DIR / "flashcards.json"

st.set_page_config(page_title="🧠 Flashcards", layout="wide")
st.title("🧠 Interactive Flashcards")

# -------------------------------
# LOAD FLASHCARDS
# -------------------------------
def load_flashcards():
    if not FLASHCARDS_FILE.exists():
        st.error(f"❌ Flashcards file not found at {FLASHCARDS_FILE}")
        st.stop()
    with open(FLASHCARDS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

flashcards = load_flashcards()

# -------------------------------
# FLASHCARD DISPLAY
# -------------------------------
st.markdown("### 📚 Browse and Study Flashcards")

if not flashcards:
    st.warning("⚠️ No flashcards found.")
    st.stop()

# Layout options
col_count = st.slider("Number of cards per row:", 1, 4, 2)
cols = st.columns(col_count)

# State management for flipped cards
if "flipped" not in st.session_state:
    st.session_state.flipped = [False] * len(flashcards)

# Show flashcards
for idx, card in enumerate(flashcards):
    col = cols[idx % col_count]
    with col:
        st.markdown("---")
        if st.session_state.flipped[idx]:
            st.markdown(
                f"""
                <div style='background-color:#f0f2f6; padding:20px; border-radius:15px; min-height:300px;'>
                    <h4>🪄 Back</h4>
                    <p style='font-size:0.95em;'>{card['back']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""
                <div style='background-color:#e8f0fe; padding:20px; border-radius:15px; min-height:300px;'>
                    <h4>📘 Front</h4>
                    <p style='font-size:1.05em; font-weight:bold;'>{card['front']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        # Toggle button
        if st.button("🔁 Flip", key=f"flip_{idx}"):
            st.session_state.flipped[idx] = not st.session_state.flipped[idx]
            st.rerun()  # ✅ updated from st.experimental_rerun()

st.markdown("---")
st.info("💡 Tip: Adjust the slider above to view multiple flashcards side-by-side.")
```

## 📁 `pages/5_Flashcard_per_subject.py`

```python
import streamlit as st
import json
from pathlib import Path

# -------------------------------
# CONFIGURATION
# -------------------------------
st.set_page_config(page_title="🧠 Flashcards", layout="wide")
st.title("🧠 Interactive Flashcards")

BASE_DIR = Path(__file__).resolve().parents[1]
FLASHCARDS_FILE = BASE_DIR / "flashcards.json"

# -------------------------------
# LOAD FLASHCARDS
# -------------------------------
def load_flashcards():
    if not FLASHCARDS_FILE.exists():
        st.error(f"❌ Flashcards file not found at {FLASHCARDS_FILE}")
        st.stop()
    with open(FLASHCARDS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

flashcards = load_flashcards()

# -------------------------------
# DOMAIN FILTERING
# -------------------------------
st.markdown("### 🔍 Filter Flashcards by Domain")

def extract_domain(card):
    """
    Extracts domain from the 'front' text.
    Expected format: "🧩 Something\n📘 Domain: Data Quality"
    """
    front = card.get("front", "")
    if "Domain:" in front:
        return front.split("Domain:")[1].strip()
    return "Unknown"

# Unique domains
domains = sorted(list({extract_domain(c) for c in flashcards}))

# Selector
selected_domains = st.multiselect(
    "Choose one or more domains:",
    options=domains,
    default=domains,  # Show all by default
)

# Filtered list
filtered_cards = [
    c for c in flashcards
    if extract_domain(c) in selected_domains
]

st.markdown(f"### 📚 Showing {len(filtered_cards)} flashcards")

# -------------------------------
# FLASHCARD DISPLAY
# -------------------------------
col_count = st.slider("Number of cards per row:", 1, 4, 2)
cols = st.columns(col_count)

# Flip-state management
if "flipped" not in st.session_state or len(st.session_state.flipped) != len(filtered_cards):
    st.session_state.flipped = [False] * len(filtered_cards)

# Display cards
for idx, card in enumerate(filtered_cards):
    col = cols[idx % col_count]
    with col:
        st.markdown("---")

        # FRONT or BACK
        if st.session_state.flipped[idx]:
            # Back side
            st.markdown(
                f"""
                <div style='background-color:#f0f2f6; padding:20px; border-radius:15px; min-height:300px;'>
                    <h4>🪄 Back</h4>
                    <p style='font-size:0.95em;'>{card['back']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            # Front side
            st.markdown(
                f"""
                <div style='background-color:#e8f0fe; padding:20px; border-radius:15px; min-height:300px;'>
                    <h4>📘 Front</h4>
                    <p style='font-size:1.05em; font-weight:bold;'>{card['front']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        # Flip button
        if st.button("🔁 Flip", key=f"flip_{idx}"):
            st.session_state.flipped[idx] = not st.session_state.flipped[idx]
            st.rerun()

st.markdown("---")
st.info("💡 Tip: Use the filter dropdown to focus on specific domains.")
```

## 📁 `pages/6_Node_Cleanup.py`

```python
import streamlit as st
import json
import difflib
from pathlib import Path
import networkx as nx

# ==============================
# CONFIGURATION
# ==============================
BASE_DIR = Path(__file__).resolve().parents[1]
GRAPH_FILE = BASE_DIR / "merged_graph.json"
MERGE_LOG = BASE_DIR / "merge_log.txt"

st.set_page_config(page_title="🧹 Node Cleanup", layout="wide")
st.title("🧹 Knowledge Graph — Node Cleanup & QA")

# ==============================
# LOAD GRAPH DATA
# ==============================
if not GRAPH_FILE.exists():
    st.error("❌ merged_graph.json not found. Please run build_graph.py first.")
    st.stop()

with open(GRAPH_FILE, "r", encoding="utf-8") as f:
    graph_data = json.load(f)

G = nx.DiGraph()
for node_name, props in graph_data["nodes"].items():
    G.add_node(node_name, **props)
for edge in graph_data["edges"]:
    G.add_edge(edge["source"], edge["target"], type=edge["type"])

# ==============================
# HELPER FUNCTIONS
# ==============================
def find_incomplete_nodes(graph):
    """Return all nodes missing definition/domain/description."""
    incomplete = []
    for node, props in graph.nodes(data=True):
        if (
            not props.get("domain")
            and not props.get("definition")
            and not props.get("description")
            and not props.get("properties")
        ):
            incomplete.append(node)
    return sorted(incomplete)

def find_complete_nodes(graph):
    """Return nodes that have domain, definition, and description."""
    complete = []
    for node, props in graph.nodes(data=True):
        if (
            props.get("domain")
            or props.get("definition")
            or props.get("description")
            or props.get("properties")
        ):
            complete.append(node)
    return sorted(complete)

def suggest_merges(node_name, candidates):
    """Fuzzy matching to find best merge targets."""
    return difflib.get_close_matches(node_name, candidates, n=5, cutoff=0.3)

def merge_nodes(graph_data, old_node, new_node):
    """Merge one node into another."""
    old_props = graph_data["nodes"].get(old_node, {})
    new_props = graph_data["nodes"].get(new_node, {})

    # Merge properties
    merged_props = new_props.get("properties", {})
    merged_props.update(old_props.get("properties", {}))
    graph_data["nodes"][new_node]["properties"] = merged_props

    # Merge domain/definition/description if missing
    for key in ["domain", "definition", "description"]:
        if not new_props.get(key) and old_props.get(key):
            graph_data["nodes"][new_node][key] = old_props[key]

    # Redirect edges
    for edge in graph_data["edges"]:
        if edge["source"] == old_node:
            edge["source"] = new_node
        if edge["target"] == old_node:
            edge["target"] = new_node

    # Remove node
    if old_node in graph_data["nodes"]:
        del graph_data["nodes"][old_node]

    # Log
    with open(MERGE_LOG, "a", encoding="utf-8") as log:
        log.write(f"Merged {old_node} → {new_node}\n")

    return graph_data

def save_graph(graph_data):
    with open(GRAPH_FILE, "w", encoding="utf-8") as f:
        json.dump(graph_data, f, indent=2, ensure_ascii=False)
    st.success("💾 Graph saved successfully!")


# ==============================
# COMPLETE NODES
# ==============================
st.header("✅ Complete Nodes")

complete_nodes = find_complete_nodes(G)
st.write(f"Found **{len(complete_nodes)}** complete nodes (nodes with metadata).")

st.dataframe({"Complete Nodes": complete_nodes})

st.download_button(
    "⬇️ Download Complete Nodes as JSON",
    data=json.dumps(complete_nodes, indent=2),
    file_name="complete_nodes.json"
)

st.divider()

# ==============================
# INCOMPLETE NODES
# ==============================
st.header("⚠️ Incomplete Nodes")

incomplete_nodes = find_incomplete_nodes(G)
if not incomplete_nodes:
    st.success("🎉 No incomplete nodes — everything is fully enriched!")
    st.stop()

st.write(f"Found **{len(incomplete_nodes)}** incomplete nodes.")
st.dataframe({"Incomplete Nodes": incomplete_nodes})

st.download_button(
    "⬇️ Download Incomplete Nodes as JSON",
    data=json.dumps(incomplete_nodes, indent=2),
    file_name="incomplete_nodes.json"
)

st.divider()

# ==============================
# MERGE TOOL
# ==============================
st.header("🔧 Fix / Merge Incomplete Nodes")

col1, col2 = st.columns(2)

with col1:
    selected_incomplete = st.selectbox("Select incomplete node:", [""] + incomplete_nodes)

with col2:
    all_defined_nodes = sorted(list(graph_data["nodes"].keys()))
    selected_merge_target = st.selectbox("Merge into (existing node):", [""] + all_defined_nodes)

if selected_incomplete:
    st.subheader(f"🔍 Suggestions for: `{selected_incomplete}`")
    suggestions = suggest_merges(selected_incomplete, all_defined_nodes)
    if suggestions:
        st.info("Recommended merge targets:")
        st.write(suggestions)
    else:
        st.warning("No close matches found automatically.")

# ==============================
# MERGE ACTION
# ==============================
if st.button("🚀 Merge Now"):
    if not selected_incomplete or not selected_merge_target:
        st.warning("Please select both nodes.")
    elif selected_incomplete == selected_merge_target:
        st.warning("Cannot merge a node into itself.")
    else:
        graph_data = merge_nodes(
            graph_data,
            old_node=selected_incomplete,
            new_node=selected_merge_target
        )
        save_graph(graph_data)
        st.rerun()
```

## 📁 `requirements.txt`

```
streamlit
networkx
pandas
numpy
matplotlib
plotly
pyvis
python-louvain
```

## 📁 `structure_code.py`

```python
import os

IGNORE_DIRS = {
    "__pycache__", ".git", ".idea", ".vscode", "venv", ".venv",
    "env", "build", "dist", "node_modules", "site-packages", "lib"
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

## 📁 `visualize_graph.py`

```python
import json
from pyvis.network import Network

# --- CONFIG ---
GRAPH_FILE = "merged_graph.json"
OUTPUT_FILE = "knowledge_graph.html"

# --- LOAD MERGED GRAPH ---
with open(GRAPH_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

net = Network(height="750px", width="100%", bgcolor="#111111", font_color="white", directed=True)
net.barnes_hut(gravity=-20000, central_gravity=0.3, spring_length=150, spring_strength=0.02)

# --- ADD NODES ---
for entity, props in data["nodes"].items():
    domain = props.get("domain", "Unknown")
    definition = props.get("definition", "")
    label = f"{entity}"
    title = f"<b>{entity}</b><br>{definition}<br><i>{domain}</i>"
    net.add_node(entity, label=label, title=title, group=domain)

# --- ADD EDGES ---
for edge in data["edges"]:
    net.add_edge(edge["source"], edge["target"], title=edge["type"], label=edge["type"])

# --- SAVE TO HTML ---
net.show(OUTPUT_FILE)
print(f"✅ Interactive graph saved to {OUTPUT_FILE}")
```
