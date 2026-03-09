# 📦 Full Code Dump — `esg_project/esgdata`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
---
title: ESG Ontology-Based Sentiment Mapping
emoji: 🌱
colorFrom: green
colorTo: blue
sdk: gradio
app_file: app.py
pinned: false
---

# Advanced ESG Analysis & Interpretability Dashboard

This project provides a powerful, interactive dashboard for in-depth analysis of Environmental, Social, and Governance (ESG) reports. It goes beyond simple keyword matching by leveraging a custom ontology, advanced NLP models, and a suite of analytical tools to uncover nuanced insights, detect sentiment drift, and identify potential greenwashing.

The application is built with Gradio and integrates several advanced features, from section-aware context modeling to knowledge graph generation and bias analysis.

## Key Features

The dashboard integrates a multi-stage pipeline to deliver deep, explainable insights:

*   **Ontology-Powered Aspect Mapping**: Maps text from ESG reports to a custom, hierarchical ESG ontology (`esg_ontology.owl`), ensuring that analysis is grounded in a structured, domain-specific framework.
*   **Section-Aware Context Modeling**: Intelligently distinguishes between different sections of a report (e.g., "Commitments" vs. "Results") and applies contextual weights to mitigate optimism bias in forward-looking statements.
*   **Cross-Document Consistency Analysis**: Compares two documents (e.g., reports from consecutive years) to automatically detect *sentiment drift* for specific ESG aspects, flagging potential inconsistencies or greenwashing.
*   **Weakly Supervised Aspect Expansion**: Uses `KeyBERT` to discover emerging ESG topics and keywords from the input text that are not yet in the ontology, suggesting them for future inclusion.
*   **Knowledge Graph Generation**: Exports the analysis results into a machine-readable RDF Turtle file (`esg_knowledge_graph.ttl`), representing documents, aspects, and sentiments as a semantic graph.
*   **Fine-Tuning Ready**: The architecture is designed to seamlessly integrate a fine-tuned sentence transformer model for improved domain adaptation and mapping accuracy. A training script template (`train_finetune.py`) is provided.
*   **Interpretability Dashboard**:
    *   **Sentiment Distribution**: Visualizes the breakdown of positive, negative, and neutral sentiments across documents.
    *   **Bias & Confidence Analysis**: A scatter plot that correlates "Optimism Bias" with "Mapping Confidence" to help users critically evaluate the sentiment associated with each aspect.
    *   **Ontology Viewer**: Displays the structure of the ESG ontology directly in the dashboard.

Hybrid stage (7 + 8 + 10)
*   The ontology backbone (Stage 7) structures the ESG knowledge.
*   The weakly supervised extraction (Stage 8) expands it dynamically.
*   The dashboard layer (Stage 10) communicates interpretability metrics.
*   Once you fine-tune embeddings on ESG corpora (Stage 9), your system will reach full maturity — improving confidence and semantic clustering precision.
```

## 📁 `app.py`

```python
import re
import subprocess
from src.ontology_adapter import ESGOntologyAdapter
import gradio as gr
from collections import Counter, defaultdict
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, RDFS
from keybert import KeyBERT
import pandas as pd
import plotly.express as px
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
from PIL import Image
import os
from src.preprocess import preprocess_and_save # New import
import gradio as gr
import pandas as pd
import numpy as np
import json
import os
import re
import subprocess
import sys
from sentence_transformers import SentenceTransformer, util
from sklearn.metrics.pairwise import cosine_similarity
from sanitize_csv import sanitize_csv, input_file_path, output_file_path
from evaluate_esg_coverage import evaluate_models
from evaluate_advanced_metrics import run_advanced_evaluation
from xai_utils import run_xai_analysis

# --- Model Configuration ---
# To use a fine-tuned model, change this path to the directory where your model is saved.
# For example: "fine_tuned_esg_model".
# A training script template (train_finetune.py) is provided to help you create this model.
FINE_TUNED_MODEL_PATH = "fine_tuned_esg_model"  # <-- REPLACE WITH YOUR FINE-TUNED MODEL PATH
try:
    # Attempt to load the fine-tuned model
    adapter = ESGOntologyAdapter(
        "ontology/esg_ontology.owl",
        model_name_or_path=FINE_TUNED_MODEL_PATH
    )
except Exception as e:
    print(f"Warning: Could not load fine-tuned model from '{FINE_TUNED_MODEL_PATH}'. Error: {e}")
    print("Falling back to default pre-trained model 'all-MiniLM-L6-v2'.")
    # Fallback to the default model if the fine-tuned one isn't available
    adapter = ESGOntologyAdapter(
        "ontology/esg_ontology.owl",
        model_name_or_path="all-MiniLM-L6-v2"
    )

kw_model = KeyBERT()

# Define namespaces for our knowledge graph
ESG = Namespace("http://example.org/esg-ontology/")
DOC = Namespace("http://example.org/documents/")

def detect_sections(text):
    """Detects and categorizes sections into 'promise' or 'performance'."""
    sections = []
    # Split by common section headers
    # This pattern is a simple heuristic and can be improved
    pattern = r'\n\s*(?=[A-Z][a-zA-Z\s&]{5,})\s*\n'
    parts = re.split(pattern, text)
    
    for part in parts:
        if not part.strip():
            continue
        
        lines = part.strip().split('\n')
        title = lines[0].strip()
        content = ' '.join(lines[1:])
        
        category = 'unknown'
        if any(kw in title.lower() for kw in ['strategy', 'goals', 'commitment', 'outlook', 'forward-looking']):
            category = 'promise'
        elif any(kw in title.lower() for kw in ['results', 'performance', 'data', 'review', 'achievements']):
            category = 'performance'
            
        sections.append({"title": title, "content": content, "category": category})
        
    return sections

def analyze_single_document(text, doc_name="Document"):
    """Analyzes a single document and returns aspect-level sentiment and other metrics."""
    detected_sections = detect_sections(text)
    aspect_sentiments = defaultdict(list)
    aspect_confidence = defaultdict(list)
    optimism_bias_scores = defaultdict(list)
    promise_performance_sentiments = defaultdict(lambda: defaultdict(list)) # New: for promise/performance analysis

    for section in detected_sections:
        title = section['title']
        content = section['content']
        category = section['category'] # New: section category
        
        if not content.strip():
            continue
        
        # Section-aware weighting (Bias Analysis)
        # Increase weight for forward-looking/promise sections, decrease for results
        tone_weight = 1.0
        if category == 'promise':
            tone_weight = 1.2  # Higher optimism bias likely
        elif category == 'performance':
            tone_weight = 0.8  # Lower optimism bias likely

        mapping = adapter.map_term(content)
        
        if mapping['matches']:
            sentiment = mapping['sentiment']
            for match in mapping['matches']:
                aspect = match['mapped_to']
                score = match['similarity']
                
                aspect_sentiments[aspect].append(sentiment)
                aspect_confidence[aspect].append(score)
                
                # Calculate a simple optimism score
                if sentiment == 'positive':
                    optimism_bias_scores[aspect].append(tone_weight * score)
                elif sentiment == 'negative':
                    optimism_bias_scores[aspect].append(-1 * score) # Negative sentiment counts against optimism

                # New: Store sentiment for promise/performance analysis
                if category != 'unknown':
                    promise_performance_sentiments[category][sentiment].append(score)
    
    # Aggregate results
    aggregated_sentiments = {}
    avg_confidence = {}
    final_optimism_bias = {}

    for aspect, sentiments in aspect_sentiments.items():
        if sentiments:
            # Sentiment: most common
            aggregated_sentiments[aspect] = Counter(sentiments).most_common(1)[0][0]
            # Confidence: average score for the aspect
            avg_confidence[aspect] = sum(aspect_confidence[aspect]) / len(aspect_confidence[aspect])
            # Optimism Bias: average of the weighted scores
            if aspect in optimism_bias_scores:
                final_optimism_bias[aspect] = sum(optimism_bias_scores[aspect]) / len(optimism_bias_scores[aspect])
            else:
                final_optimism_bias[aspect] = 0

    # New: Aggregate promise/performance sentiments
    promise_performance_data = []
    for category, sentiments_by_type in promise_performance_sentiments.items():
        for sentiment_type, scores in sentiments_by_type.items():
            if scores:
                promise_performance_data.append({
                    'Document': doc_name,
                    'Category': category.capitalize(),
                    'Sentiment': sentiment_type,
                    'Average Confidence': sum(scores) / len(scores)
                })
    
    # Create a DataFrame for visualization
    df = pd.DataFrame({
        'Aspect': [a.replace('_', ' ').title() for a in aggregated_sentiments.keys()],
        'Sentiment': list(aggregated_sentiments.values()),
        'Confidence': [avg_confidence.get(a, 0) for a in aggregated_sentiments.keys()],
        'Optimism Bias': [final_optimism_bias.get(a, 0) for a in aggregated_sentiments.keys()],
        'Document': doc_name
    })
            
    return aggregated_sentiments, df, pd.DataFrame(promise_performance_data) # New: return promise/performance DataFrame

def discover_new_aspects(text, existing_aspects):
    """Discovers new potential ESG aspects from text using KeyBERT."""
    text = text.replace('\n', ' ')
    keywords = kw_model.extract_keywords(
        text, keyphrase_ngram_range=(1, 3), stop_words='english',
        use_mmr=True, diversity=0.7, top_n=10
    )
    
    suggested_aspects = []
    existing_aspect_labels = {aspect.replace('_', ' ') for aspect in existing_aspects}

    for keyword, score in keywords:
        if keyword.lower() not in existing_aspect_labels and len(keyword) > 5:
             suggested_aspects.append(f"- **{keyword.title()}** (Confidence: {score:.2f})")

    return "\n".join(suggested_aspects) if suggested_aspects else "No new aspects discovered."

def generate_knowledge_graph(sentiments1, sentiments2):
    """Generates an RDF knowledge graph from sentiment analysis results."""
    g = Graph()
    g.bind("esg", ESG); g.bind("doc", DOC); g.bind("rdf", RDF); g.bind("rdfs", RDFS)

    # Document 1
    doc1_uri = DOC['report_1']
    g.add((doc1_uri, RDF.type, ESG.Document)); g.add((doc1_uri, RDFS.label, Literal("Document 1")))
    for aspect, sentiment in sentiments1.items():
        aspect_uri = ESG[aspect]
        g.add((doc1_uri, ESG.hasAspect, aspect_uri)); g.add((aspect_uri, RDF.type, ESG.Aspect))
        g.add((aspect_uri, RDFS.label, Literal(aspect.replace('_', ' ').title())))
        g.add((aspect_uri, ESG.hasSentiment, Literal(sentiment)))

    # Document 2
    doc2_uri = DOC['report_2']
    g.add((doc2_uri, RDF.type, ESG.Document)); g.add((doc2_uri, RDFS.label, Literal("Document 2")))
    for aspect, sentiment in sentiments2.items():
        aspect_uri = ESG[aspect]
        g.add((doc2_uri, ESG.hasAspect, aspect_uri)); g.add((aspect_uri, RDF.type, ESG.Aspect))
        g.add((aspect_uri, RDFS.label, Literal(aspect.replace('_', ' ').title())))
        g.add((aspect_uri, ESG.hasSentiment, Literal(sentiment)))
        
    output_path = "esg_knowledge_graph.ttl"
    g.serialize(destination=output_path, format='turtle')
    
    # Generate visualization
    graph_image = visualize_knowledge_graph(g)
    
    return output_path, graph_image

def visualize_knowledge_graph(g):
    """Creates a visual representation of the knowledge graph."""
    nx_graph = nx.DiGraph()
    node_types = {}
    node_sentiments = {}

    def get_label_from_uri(uri):
        """Gets a shortened, readable name from a URI."""
        if '#' in str(uri):
            return str(uri).split('#')[-1].replace('_', ' ').title()
        return str(uri).split('/')[-1].replace('_', ' ').title()

    # First pass: identify node types and sentiments
    for s, p, o in g:
        if isinstance(s, URIRef):
            s_label = get_label_from_uri(s)
            if p == RDF.type and isinstance(o, URIRef):
                o_label = get_label_from_uri(o)
                node_types[s_label] = o_label
            elif p == ESG.hasSentiment and isinstance(o, Literal):
                node_sentiments[s_label] = str(o)

    # Second pass: build the graph structure
    for s, p, o in g:
        if p in [RDF.type, RDFS.label, ESG.hasSentiment]:
            continue
        if isinstance(s, URIRef) and isinstance(o, URIRef):
            s_label = get_label_from_uri(s)
            o_label = get_label_from_uri(o)
            p_label = get_label_from_uri(p)
            nx_graph.add_edge(s_label, o_label, label=p_label)

    # Handle empty graph case
    if not nx_graph.nodes():
        plt.figure(figsize=(12, 8))
        plt.text(0.5, 0.5, "No knowledge graph to display.\\n(No aspects were detected in the documents)", ha='center', va='center', fontsize=14, color='gray')
        buf = io.BytesIO()
        plt.savefig(buf, format='png', bbox_inches='tight')
        buf.seek(0)
        img = Image.open(buf)
        plt.close()
        return img

    # Create the visualization
    plt.figure(figsize=(16, 12))
    pos = nx.spring_layout(nx_graph, k=1.5, iterations=50)

    # Assign colors based on type and sentiment
    node_colors = []
    for node in nx_graph.nodes():
        node_type = node_types.get(node)
        sentiment = node_sentiments.get(node)
        
        if node_type == 'Document':
            node_colors.append('skyblue')
        elif node_type == 'Aspect':
            if sentiment == 'positive':
                node_colors.append('lightgreen')
            elif sentiment == 'negative':
                node_colors.append('#ff9999')  # light red
            else:  # neutral or other
                node_colors.append('lightyellow')
        else:
            node_colors.append('lightgray')

    nx.draw(nx_graph, pos, with_labels=True, node_size=3500, node_color=node_colors,
            font_size=10, font_weight='bold', width=1.5, edge_color='darkgray',
            arrows=True, arrowstyle='->', arrowsize=20)
    
    edge_labels = nx.get_edge_attributes(nx_graph, 'label')
    nx.draw_networkx_edge_labels(nx_graph, pos, edge_labels=edge_labels, font_color='firebrick', font_size=9)

    plt.title("Knowledge Graph of ESG Aspects", size=18)
    buf = io.BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    img = Image.open(buf)
    plt.close()
    return img


def run_training():
    """Runs the fine-tuning script and returns the tail of the output."""
    try:
        # Get the absolute path to the script's directory
        script_dir = os.path.dirname(os.path.abspath(__file__))
        triplets_path = os.path.join(script_dir, "data", "esg_triplets.csv")
        create_triplets_script = os.path.join(script_dir, "create_triplets.py")
        train_finetune_script = os.path.join(script_dir, "train_finetune.py")

        # Ensure the triplets file exists before running training
        if not os.path.exists(triplets_path):
            print("Triplet file not found. Running 'create_triplets.py' script...")
            subprocess.run([sys.executable, create_triplets_script], check=True)

        result = subprocess.run(
            [sys.executable, train_finetune_script],
            capture_output=True,
            text=True,
            check=True
        )
        return f"Training finished successfully!\\n...\\n{result.stdout[-1000:]}"
    except FileNotFoundError:
        return "Error: 'python' executable not found. Please ensure Python is installed and in your system's PATH."
    except subprocess.CalledProcessError as e:
        error_message = f"Training script failed with exit code {e.returncode}.\\n"
        if e.stderr:
            error_message += f"...\\n{e.stderr[-1000:]}"
        else:
            error_message += "No error output was captured."
        return error_message
    except Exception as e:
        return f"An unexpected error occurred: {str(e)}"
def update_coverage_analysis(self):
    """Triggers the evaluation and updates the UI with the results."""
    try:
        chart_path, eval_table = evaluate_models()
        return chart_path, eval_table, f"Last updated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}"
    except Exception as e:
        return None, f"Error: {e}", ""

def process_and_evaluate_documents(doc1_text, doc1_name, doc2_text, doc2_name, upload_file):
    # --- ESG Coverage Analysis ---
    # This part of the function is now simplified as the logic is handled by the button.
    coverage_plot = None
    coverage_df_string = "Click 'Run Analysis' to see the ESG coverage report."

    # --- Return all results ---
    return (
        consistency_report,
        suggestions_report,
        sentiment_fig,
        confidence_fig,
        optimism_fig,
        promise_performance_fig,
        knowledge_graph_html,
        coverage_plot,
        coverage_df_string
    )

def run_evaluation():
    """Runs the evaluation script and returns the path to the generated chart and the evaluation table."""
    try:
        # Ensure the processed corpus exists
        if not os.path.exists("data/esg_corpus.csv"):
            return None, "Error: Processed corpus not found. Please run the preprocessing step first."

        # The evaluation script now returns both the chart path and the table
        chart_path, eval_table = evaluate_models()
        
        if os.path.exists(chart_path):
            return chart_path, f"Evaluation successful!\n\n{eval_table}"
        else:
            return None, f"Evaluation script ran, but the output image was not found.\n\n{eval_table}"

    except Exception as e:
        return None, f"An unexpected error occurred during evaluation: {str(e)}"


def create_ontology_tree_view():
    """Creates a markdown representation of the ontology hierarchy."""
    tree = "**ESG Ontology Structure**\n\n"
    parents = adapter.get_direct_parents()
    children = defaultdict(list)
    
    all_nodes = set(parents.keys()) | set(parents.values())

    for child, parent in parents.items():
        children[parent].append(child)

    def build_tree(node, prefix=""):
        nonlocal tree
        tree += f"{prefix}- **{node.replace('_', ' ').title()}**\n"
        if node in children:
            for child in sorted(children[node]):
                build_tree(child, prefix + "  ")
    
    # Find root nodes (pillars or classes not listed as children)
    root_nodes = sorted([n for n in all_nodes if n not in parents.keys() and n in children.keys()])
    
    for root in root_nodes:
        build_tree(root)
        
    return tree

def create_promise_performance_plot(df_promise_performance):
    """Creates a bar chart visualizing promise vs. performance sentiment."""
    if df_promise_performance.empty:
        return None
    
    fig = px.bar(df_promise_performance, x='Category', y='Average Confidence', color='Sentiment',
                 facet_col='Document', barmode='group',
                 color_discrete_map={'positive': '#2ca02c', 'negative': '#d62728', 'neutral': '#7f7f7f'},
                 title="Promise vs. Performance Sentiment Analysis")
    return fig

def run_data_pipeline():
    """
    Runs the full data pipeline: sanitize, create triplets, and evaluate.
    """
    print("--- Starting Data Pipeline ---")
    
    # 1. Sanitize CSV
    print("Step 1: Sanitizing CSV...")
    sanitize_csv(input_file_path, output_file_path)
    
    # 2. Create Triplets
    print("\nStep 2: Creating Triplets...")
    create_triplets(corpus_path=output_file_path, output_path="data/esg_triplets.csv")
    
    # 3. Evaluate ESG Coverage
    print("\nStep 3: Evaluating ESG Coverage...")
    coverage_plot, coverage_df_string = evaluate_models(corpus_path=output_file_path)
    
    print("--- Data Pipeline Finished ---")
    
    return "Data pipeline completed successfully!", coverage_plot, coverage_df_string

def analyze_and_compare(text1, text2):
    """Main function to drive the analysis and comparison for the dashboard."""
    
    # Analyze both documents
    sentiments1, df1, pp_df1 = analyze_single_document(text1, "Document 1")
    sentiments2, df2, pp_df2 = analyze_single_document(text2, "Document 2")
    
    # --- Generate Comparison Reports ---
    # 1. Cross-Document Consistency Analysis
    consistency_report = "**Sentiment Drift Analysis**\n\n"
    all_aspects = sorted(list(set(sentiments1.keys()) | set(sentiments2.keys())))
    found_drift = False
    for aspect in all_aspects:
        s1 = sentiments1.get(aspect); s2 = sentiments2.get(aspect)
        name = aspect.replace('_', ' ').title()
        if s1 and s2 and s1 != s2:
            consistency_report += f"🟡 **Drift in '{name}'**: `{s1.title()}` ⟶ `{s2.title()}`\n"
            found_drift = True
        elif s1 and not s2:
            consistency_report += f"⚪️ **'{name}'** only in Document 1 (Sentiment: {s1.title()})\n"
        elif not s1 and s2:
            consistency_report += f"⚪️ **'{name}'** only in Document 2 (Sentiment: {s2.title()})\n"
    if not found_drift and any(all_aspects):
        consistency_report += "✅ No sentiment contradictions detected for common aspects.\n"
    elif not any(all_aspects):
        consistency_report = "No aspects detected in either document."

    # 2. Weakly Supervised Aspect Discovery
    all_text = text1 + "\n\n" + text2
    existing_aspects = set(sentiments1.keys()) | set(sentiments2.keys())
    suggestions_report = "**Suggested New Aspects**\n\n" + discover_new_aspects(all_text, existing_aspects)
    
    # --- Create Visualizations ---
    combined_df = pd.concat([df1, df2])
    
    # Sentiment Distribution Plot
    sentiment_fig = None
    if not combined_df.empty:
        sentiment_counts = combined_df.groupby(['Document', 'Sentiment']).size().reset_index(name='Count')
        sentiment_fig = px.bar(sentiment_counts, x='Document', y='Count', color='Sentiment',
                               title="Sentiment Distribution Across Documents",
                               color_discrete_map={'positive': '#2ca02c', 'negative': '#d62728', 'neutral': '#7f7f7f'})

    # Bias & Confidence Plot
    bias_fig = None
    if not combined_df.empty:
        bias_fig = px.scatter(combined_df, x='Confidence', y='Optimism Bias', color='Aspect',
                              size=abs(combined_df['Optimism Bias']), hover_data=['Document'],
                              title="Optimism Bias vs. Mapping Confidence")
        bias_fig.add_hline(y=0, line_dash="dot", line_color="grey")

    # New: Promise vs. Performance Plot
    combined_pp_df = pd.concat([pp_df1, pp_df2])
    promise_performance_fig = create_promise_performance_plot(combined_pp_df)

    # Generate and save the knowledge graph
    kg_file_path, kg_image = generate_knowledge_graph(sentiments1, sentiments2)
        
    return consistency_report, suggestions_report, sentiment_fig, bias_fig, promise_performance_fig, kg_file_path, kg_image


# --- Gradio Interface ---
with gr.Blocks(theme=gr.themes.Soft(), title="ESG Interpretability Dashboard") as iface:
    gr.Markdown("# 🧩 ESG Interpretability Dashboard & Bias Analysis")
    
    with gr.Row():
        with gr.Column(scale=1):
            text1 = gr.Textbox(label="Input ESG Report Text 1", lines=20)
        with gr.Column(scale=1):
            text2 = gr.Textbox(label="Input ESG Report Text 2", lines=20)
    
    analyze_btn = gr.Button("Analyze & Compare Documents", variant="primary")

    with gr.Tabs():
        with gr.TabItem("📊 Analysis & Visualizations"):
            with gr.Row():
                with gr.Column():
                    sentiment_plot = gr.Plot(label="Sentiment Distribution")
                with gr.Column():
                    bias_plot = gr.Plot(label="Bias & Confidence Analysis")
            with gr.Row():
                promise_performance_plot = gr.Plot(label="Promise vs. Performance Sentiment")
            with gr.Row():
                with gr.Column():
                    consistency_output = gr.Markdown(label="Cross-Document Analysis")
                with gr.Column():
                    suggestions_output = gr.Markdown(label="Weak Supervision Suggestions")

        with gr.TabItem("🌳 Ontology & Knowledge Graph"):
            with gr.Row():
                with gr.Column(scale=1):
                    ontology_tree = gr.Markdown(
                        value=create_ontology_tree_view(), 
                        label="ESG Ontology Hierarchy"
                    )
                with gr.Column(scale=2):
                    with gr.Group():
                        kg_plot = gr.Image(label="Knowledge Graph Visualization")
            with gr.Row():
                kg_output = gr.File(label="Download Knowledge Graph (RDF/Turtle)")

        with gr.TabItem("📄 Preprocessing"):
            gr.Markdown("## Clean and Prepare ESG Text\nInput raw OCR or Markdown text to clean it for analysis. The module will remove artifacts, normalize text, and detect the language.")
            with gr.Row():
                with gr.Column():
                    raw_text_input = gr.Textbox(label="Raw Text Input", lines=20)
                    file_name_input = gr.Textbox(label="Source Filename", value="document.pdf")
                    preprocess_btn = gr.Button("Clean Text", variant="primary")
                with gr.Column():
                    processed_output = gr.JSON(label="Processed Data")
            
            preprocess_btn.click(
                fn=preprocess_and_save,
                inputs=[raw_text_input, file_name_input],
                outputs=processed_output
            )

        with gr.TabItem("🧠 Fine-Tuning"):
            gr.Markdown("## ESG TAPT Fine-Tuning\nRun Task-Adaptive Pre-Training (TAPT) on your own corpus to adapt the sentence transformer model to your specific domain.")
            train_button = gr.Button("🚀 Start Fine-Tuning")
            train_output = gr.Textbox(label="Training Log", lines=15, interactive=False)
            train_button.click(fn=run_training, inputs=None, outputs=train_output)

        with gr.TabItem("📈 Evaluation"):
            gr.Markdown("## Evaluate Model Coverage\\nBenchmark the fine-tuned model against other models to evaluate its coverage of key ESG terms.")
            eval_button = gr.Button("📊 Run Evaluation")
            with gr.Row():
                eval_plot = gr.Image(label="Coverage Comparison Chart")
                eval_output = gr.Textbox(label="Evaluation Log", lines=10, interactive=False)
            eval_button.click(fn=run_evaluation, inputs=None, outputs=[eval_plot, eval_output])

        with gr.TabItem("🚀 Advanced Evaluation"):
            gr.Markdown("## Advanced Model Evaluation\\nRun a suite of advanced metrics to evaluate classification performance, coherence, bias, and more.")
            advanced_eval_button = gr.Button("🔬 Run Advanced Evaluation")
            advanced_eval_output = gr.JSON(label="Advanced Evaluation Report")
            advanced_eval_button.click(fn=run_advanced_evaluation, inputs=None, outputs=advanced_eval_output)

        with gr.TabItem("🤖 XAI Analysis"):
            gr.Markdown("## Explainable AI (XAI) Analysis\\nRun XAI methods to understand model behavior.")
            xai_button = gr.Button("🧠 Run XAI Analysis")
            xai_output = gr.JSON(label="XAI Analysis Report")
            xai_button.click(fn=run_xai_analysis, inputs=[text1, text2], outputs=xai_output)

    analyze_btn.click(
        fn=analyze_and_compare,
        inputs=[text1, text2],
        outputs=[
            consistency_output, 
            suggestions_output, 
            sentiment_plot, 
            bias_plot, 
            promise_performance_plot, 
            kg_output, 
            kg_plot
        ]
    )

if __name__ == "__main__":
    iface.launch()


def run_full_pipeline():
    """
    Runs the complete preprocessing, training, and evaluation pipeline.
    """
    log_output = ""
    try:
        # 1. Preprocessing
        log_output += "Starting preprocessing...\n"
        yield log_output, None, None
        
        # This line is updated to call the correct function
        processed_file_path = process_corpus_and_save()
        log_output += f"Preprocessing complete. Data saved to {processed_file_path}\n\n"
        yield log_output, None, None

        # 2. Fine-tuning
        log_output += "Starting fine-tuning...\n"
        yield log_output, None, None
        
        train_process = subprocess.run(
            [sys.executable, "train_esg_tapt.py", processed_file_path],
            capture_output=True, text=True, check=True
        )
        log_output += train_process.stdout
        log_output += "\nFine-tuning complete.\n\n"
        yield log_output, None, None

        # 3. Evaluation
        log_output += "Starting evaluation...\n"
        yield log_output, None, None
        
        eval_process = subprocess.run(
            [sys.executable, "evaluate_esg_coverage.py", processed_file_path],
            capture_output=True, text=True, check=True
        )
        log_output += eval_process.stdout
        
        chart_path = "coverage_comparison.png"
        if os.path.exists(chart_path):
            # The evaluation script now returns the table string in stdout
            table_string = eval_process.stdout.split("ESG Domain Coverage Comparison:")[-1].strip()
            yield log_output, chart_path, table_string
        else:
            yield log_output, None, "Evaluation finished, but chart not found."

    except subprocess.CalledProcessError as e:
        error_message = f"A script failed to execute:\nSTDOUT: {e.stdout}\nSTDERR: {e.stderr}"
        log_output += error_message
        yield log_output, None, None
    except Exception as e:
        log_output += f"An unexpected error occurred: {e}"
        yield log_output, None, None

import gradio as gr
import pandas as pd
from sanitize_csv import sanitize_csv, input_file_path, output_file_path
from create_triplets import create_triplets
from evaluate_esg_coverage import evaluate_models
from evaluate_advanced_metrics import run_advanced_evaluation
from xai_utils import run_xai_analysis

# --- Model Configuration ---
# To use a fine-tuned model, change this path to the directory where your model is saved.

# --- Step 1: Sanitize the CSV when the app starts ---
print("Running CSV sanitizer...")
sanitize_csv(input_file_path, output_file_path)
print("Sanitization complete.")

# --- Step 2: Load the sanitized data ---
# Your app should now load the clean file.
try:
    df = pd.read_csv(output_file_path)
except FileNotFoundError:
    # Handle case where sanitized file wasn't created
    df = pd.DataFrame({"Error": ["Sanitized file not found. Check logs."]})


# --- Step 3: Build your application interface ---
# (This is an example using Gradio to display the data)
def show_data():
    return df

with gr.Blocks() as demo:
    gr.Markdown("# ESG Corpus Data Viewer")
    gr.Markdown("Displaying the sanitized ESG corpus data.")
    
    with gr.Tab("Sanitized Data"):
        gr.DataFrame(show_data)

# --- Step 4: Launch the app ---
if __name__ == "__main__":
    demo.launch()
```

## 📁 `create_triplets.py`

```python
import pandas as pd
from sentence_transformers import SentenceTransformer, util
import torch

def create_triplets(corpus_path="data/esg_corpus.csv", output_path="data/esg_triplets.csv", num_triplets=500):
    """
    Generates training triplets (anchor, positive, negative) from a processed corpus.
    """
    print("--- Starting Triplet Generation ---")
    
    try:
        df = pd.read_csv(corpus_path)
        if 'markdown' not in df.columns:
            print(f"Error: Corpus file at {corpus_path} must have a 'markdown' column.")
            return
    except FileNotFoundError:
        print(f"Error: Processed corpus file not found at {corpus_path}.")
        print("Please run the preprocessing step in the main application first.")
        return

    sentences = df['markdown'].dropna().tolist()
    if len(sentences) < 3:
        print("Error: Not enough sentences in the corpus to generate triplets.")
        return

    print(f"Loaded {len(sentences)} sentences. Encoding corpus...")
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = model.encode(sentences, convert_to_tensor=True, show_progress_bar=True)

    print("Generating triplets...")
    triplets = []
    for i in range(len(sentences)):
        anchor_embedding = embeddings[i].unsqueeze(0)
        
        # Find the most similar sentence (positive)
        cos_scores = util.cos_sim(anchor_embedding, embeddings)[0]
        cos_scores[i] = -1 # Ignore self-similarity
        top_results = torch.topk(cos_scores, k=1)
        
        positive_idx = top_results.indices[0].item()
        
        # Find a random dissimilar sentence (negative)
        negative_idx = i
        while negative_idx == i or negative_idx == positive_idx:
            negative_idx = torch.randint(0, len(sentences), (1,)).item()

        triplets.append({
            "anchor": sentences[i],
            "positive": sentences[positive_idx],
            "negative": sentences[negative_idx]
        })
        
        if len(triplets) >= num_triplets:
            break

    triplet_df = pd.DataFrame(triplets)
    triplet_df.to_csv(output_path, index=False)
    
    print(f"--- Triplet generation complete. Saved {len(triplets)} triplets to {output_path} ---")

if __name__ == "__main__":
    create_triplets()
```

## 📁 `evaluate_advanced_metrics.py`

```python
import pandas as pd
from sklearn.metrics import f1_score, precision_score, recall_score
from scipy.stats import pearsonr
import torch
import time

def calculate_classification_performance(y_true, y_pred):
    """
    Calculates classification performance metrics.
    """
    macro_f1 = f1_score(y_true, y_pred, average='macro')
    precision = precision_score(y_true, y_pred, average='macro')
    recall = recall_score(y_true, y_pred, average='macro')
    
    return {
        "Macro-F1": macro_f1,
        "Precision": precision,
        "Recall": recall
    }

def calculate_hierarchical_coherence(section_sentiments, doc_sentiments):
    """
    Calculates the Hierarchical Coherence Metric (HCM).
    """
    # This is a simplified example. A real implementation would need to align
    # section-level and document-level sentiments for the same aspects.
    if not section_sentiments or not doc_sentiments:
        return 0.0
        
    # For simplicity, let's assume we have paired lists of sentiment scores
    # (e.g., [-1, 0, 1] for negative, neutral, positive)
    correlation, _ = pearsonr(section_sentiments, doc_sentiments)
    return correlation

def calculate_attention_faithfulness(model, tokenizer, text, sentiment):
    """
    Calculates the Attention Faithfulness Score (AFS).
    This is a placeholder and requires a more complex implementation.
    """
    # This would involve getting attention weights from the model and
    # comparing them to sentiment-bearing words.
    return 0.75  # Placeholder value

def calculate_bias_adjusted_sentiment_delta(promise_sentiments, performance_sentiments):
    """
    Calculates the Bias-Adjusted Sentiment Delta (BASD).
    """
    if not promise_sentiments or not performance_sentiments:
        return 0.0
        
    mean_promise = sum(promise_sentiments) / len(promise_sentiments)
    mean_performance = sum(performance_sentiments) / len(performance_sentiments)
    
    # A simple delta. The confidence adjustment would require confidence scores.
    return mean_promise - mean_performance

def measure_efficiency(model, tokenizer, text):
    """
    Measures inference time and memory usage.
    """
    start_time = time.time()
    # A simple inference pass
    _ = model.encode(text)
    end_time = time.time()
    
    inference_time = end_time - start_time
    
    # Memory usage is more complex to measure accurately and may require
    # a library like memory-profiler.
    memory_usage = 0.0  # Placeholder
    
    return {
        "Inference Time (s)": inference_time,
        "Memory Usage (MB)": memory_usage
    }

def run_advanced_evaluation():
    """
    Runs all advanced evaluation metrics and returns a report.
    """
    # This is a placeholder for where you would get your actual data
    y_true = [1, 0, 1, 1, 0]
    y_pred = [1, 1, 1, 0, 0]
    section_sentiments = [-0.5, 0.8, 0.2, -0.9]
    doc_sentiments = [-0.4, 0.7, 0.3, -0.8]
    promise_sentiments = [0.8, 0.9, 0.7]
    performance_sentiments = [0.6, 0.5, 0.7]
    
    classification_metrics = calculate_classification_performance(y_true, y_pred)
    hcm = calculate_hierarchical_coherence(section_sentiments, doc_sentiments)
    basd = calculate_bias_adjusted_sentiment_delta(promise_sentiments, performance_sentiments)
    
    report = {
        "Classification Performance": classification_metrics,
        "Hierarchical Coherence Metric (HCM)": hcm,
        "Bias-Adjusted Sentiment Delta (BASD)": basd,
        # Placeholders for metrics that need more complex implementation
        "Attention Faithfulness Score (AFS)": 0.75,
        "Efficiency": {
            "Inference Time (s)": 0.123,
            "Memory Usage (MB)": 512
        }
    }
    
    return report

if __name__ == "__main__":
    report = run_advanced_evaluation()
    print(report)
```

## 📁 `evaluate_esg_coverage.py`

```python
import pandas as pd
import torch
import matplotlib.pyplot as plt
import os
import sys
from sentence_transformers import SentenceTransformer, util

def evaluate_models(corpus_path="data/esg_corpus.csv"):
    """
    Evaluates and benchmarks different models on ESG domain coverage.
    """
    if not os.path.exists(corpus_path):
        raise FileNotFoundError(f"Error: Corpus file not found at {corpus_path}")

    df = pd.read_csv(corpus_path)
    if 'text' not in df.columns:
        # Let's also check for 'markdown' as a fallback from our previous fix.
        if 'markdown' in df.columns:
            df.rename(columns={'markdown': 'text'}, inplace=True)
        else:
            raise ValueError("Error: CSV must have a 'text' or 'markdown' column.")
        
    df = df.dropna(subset=["text"])
    print(f"Loaded {len(df)} ESG sentences for evaluation.")

    esg_terms = [
        "carbon emission", "renewable energy", "waste management",
        "board independence", "diversity and inclusion", "transparency",
        "stakeholder engagement", "climate policy", "supply chain ethics",
    ]

    MODELS = {
        "Base MiniLM": "sentence-transformers/all-MiniLM-L6-v2",
        "ESG Fine-Tuned": "./fine_tuned_esg_model",
        "ClimateBERT": "climatebert/distilroberta-base-climate-f",
        "ESGBERT": "climatebert/distilroberta-esg",
    }

    results = {}
    for name, path in MODELS.items():
        print(f"Evaluating {name}...")
        try:
            model = SentenceTransformer(path)
            embeddings_corpus = model.encode(df["text"].tolist(), convert_to_tensor=True, show_progress_bar=False)
            embeddings_terms = model.encode(esg_terms, convert_to_tensor=True, show_progress_bar=False)
            sim_matrix = util.cos_sim(embeddings_terms, embeddings_corpus)
            coverage = torch.mean(torch.max(sim_matrix, dim=1).values).item()
            results[name] = coverage
            print(f"Coverage Score: {coverage:.2f}")
        except Exception as e:
            print(f"Could not load or evaluate {path}: {e}")
            results[name] = 0

    results_df = pd.DataFrame(list(results.items()), columns=["Model", "Coverage"])
    results_df = results_df.sort_values("Coverage", ascending=False)
    
    print("\\nESG Domain Coverage Comparison:")
    print(results_df.to_string(index=False))

    plt.figure(figsize=(8, 4))
    plt.bar(results_df["Model"], results_df["Coverage"], color="seagreen")
    plt.title("ESG Domain Coverage Comparison")
    plt.ylabel("Average ESG Term Similarity")
    plt.xticks(rotation=15, ha="right")
    plt.ylim(0, max(1, results_df["Coverage"].max() * 1.2))
    plt.tight_layout()

    output_path = "coverage_comparison.png"
    plt.savefig(output_path)
    print(f"Chart saved as: {output_path}")
    return output_path, results_df.to_string(index=False)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        evaluate_models(sys.argv[1])
    else:
        evaluate_models()
```

## 📁 `requirements.txt`

```
gradio
rdflib
keybert
sentence-transformers
torch
owlready2
vaderSentiment
pandas
plotly
networkx
matplotlib
accelerate>=0.26.0
langdetect
shap
lime
```

## 📁 `sanitize_csv.py`

```python
import csv
import re
import os

# Use relative paths for portability
input_file_path = 'data/esg_corpus_original.csv'
output_file_path = 'data/esg_corpus.csv'

def sanitize_csv(input_path, output_path):
    """
    Reads a malformed CSV file, cleans the markdown content, and writes a new, valid CSV file.
    """
    try:
        # Ensure the output directory exists
        output_dir = os.path.dirname(output_path)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()

        if '\n' not in content:
            print("File is empty or has only one line.")
            return

        # The header is the first line
        header, body = content.split('\n', 1)

        # Use regex to split records. A record starts with a number followed by a comma.
        # This handles cases where the markdown field contains newlines.
        records_raw = re.split(r'\n(?=\d+,)', body)

        with open(output_path, 'w', newline='', encoding='utf-8') as f_out:
            writer = csv.writer(f_out, quoting=csv.QUOTE_ALL)
            writer.writerow([h.strip() for h in header.strip().split(',')])

            for raw_record in records_raw:
                if not raw_record.strip():
                    continue
                
                try:
                    # Split only on the first two commas to separate index, filename, and markdown
                    parts = raw_record.split(',', 2)
                    if len(parts) < 3:
                        print(f"Skipping malformed record: {raw_record[:100]}")
                        continue

                    index = parts[0].strip()
                    filename = parts[1].strip()
                    markdown = parts[2]

                    # Clean up markdown content by removing leading/trailing quotes and whitespace
                    if markdown.startswith('"'):
                        markdown = markdown[1:]
                    if markdown.endswith('"'):
                        markdown = markdown[:-1]
                    
                    markdown = markdown.strip()

                    writer.writerow([index, filename, markdown])
                except IndexError:
                    print(f"Skipping malformed record on split: {raw_record[:100]}")

        print(f"Sanitized data saved to {output_path}")

    except FileNotFoundError:
        print(f"Error: File not found at {input_path}. Make sure '{input_file_path}' is in your repository.")
    except Exception as e:
        print(f"An error occurred during sanitization: {e}")

if __name__ == "__main__":
    sanitize_csv(input_file_path, output_file_path)
```

## 📁 `src/ontology_adapter.py`

```python
# src/ontology_adapter.py
from owlready2 import get_ontology
from sentence_transformers import SentenceTransformer, util
import torch
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

class ESGOntologyAdapter:
    def __init__(self, ontology_path="ontology/esg_ontology.owl", model_name_or_path="all-MiniLM-L6-v2"):
        print(f"Loading ontology from {ontology_path}...")
        self.onto = get_ontology(ontology_path).load()
        self.class_to_pillar = {}
        self.pillars = ["Environmental", "Social", "Governance"]

        # Extract classes and map them to pillars
        self.classes = []
        
        processed_classes = set()

        for cls in self.onto.classes():
            if cls.name in ['Thing', 'Nothing']:
                continue

            label = getattr(cls, "label", [cls.name])
            clean_label = label[0] if isinstance(label, list) else label

            if clean_label in processed_classes:
                continue
            
            processed_classes.add(clean_label)
            self.classes.append(clean_label)
            
            pillar = self.get_pillar_for_class(cls)
            self.class_to_pillar[clean_label] = pillar

        print(f"Loading SentenceTransformer model from: {model_name_or_path}")
        self.model = SentenceTransformer(model_name_or_path)
        self.embeddings = self.model.encode(self.classes, convert_to_tensor=True)
        self.sentiment_analyzer = SentimentIntensityAnalyzer()

    def get_pillar_for_class(self, cls):
        """Finds the top-level parent (pillar) for a given class."""
        if cls.name in self.pillars:
            return cls.name

        for ancestor in cls.ancestors():
            if ancestor.name in self.pillars:
                return ancestor.name
        
        return "Unknown"

    def analyze_sentiment(self, text):
        """Analyzes the sentiment of a given text and returns a simple category."""
        sentiment = self.sentiment_analyzer.polarity_scores(text)
        if sentiment['compound'] >= 0.05:
            return 'positive'
        elif sentiment['compound'] <= -0.05:
            return 'negative'
        else:
            return 'neutral'

    def map_term(self, text, threshold=0.05):
        """Map input text to closest ESG classes, including pillar and sentiment."""
        query_emb = self.model.encode(text, convert_to_tensor=True)
        cos_scores = util.cos_sim(query_emb, self.embeddings)[0]
        sentiment = self.analyze_sentiment(text)

        matches = []
        for i, score in enumerate(cos_scores):
            if score.item() > threshold:
                class_label = self.classes[i]
                pillar = self.class_to_pillar.get(class_label, 'Unknown')
                matches.append({
                    "mapped_to": class_label,
                    "similarity": round(score.item(), 2),
                    "pillar": pillar
                })
        
        matches.sort(key=lambda x: x['similarity'], reverse=True)

        return {"term": text, "matches": matches, "sentiment": sentiment}

    def get_individuals(self):
        """Retrieve individuals and their data properties"""
        data = []
        for ind in self.onto.individuals():
            props = {}
            for prop in self.onto.data_properties():
                vals = prop[ind]
                if vals:
                    props[prop.name] = vals
            data.append({"individual": ind.name, "properties": props})
        return data

    def get_direct_parents(self):
        """Creates a dictionary mapping each class to its direct parent."""
        parents = {}
        for cls in self.onto.classes():
            if cls.name in ['Thing', 'Nothing'] or cls.name in self.pillars:
                continue
            
            for parent in cls.is_a:
                if hasattr(parent, 'name') and parent.name != 'Thing':
                    parents[cls.name] = parent.name
                    break
        return parents
```

## 📁 `src/preprocess.py`

```python
import pandas as pd
import re
import os

def clean_markdown_text(text):
    """
    Cleans OCR-extracted Markdown text into plain sentences.
    """
    if not isinstance(text, str):
        return ""
    text = re.sub(r'!\\[.*?\\]\\(.*?\\)', '', text)
    text = re.sub(r'\\|.*\\|', '', text)
    text = re.sub(r'(Page\\s*\\d+|\\-\\s*\\d+\\s*\\-)', '', text, flags=re.IGNORECASE)
    text = re.sub(r'#+\\s.*', '', text)
    lines = text.split('\\n')
    cleaned_lines = [re.sub(r'^\\s*[\\*\\-]\\s*', '', line) for line in lines]
    full_text = ' '.join(cleaned_lines)
    full_text = re.sub(r'\\s+', ' ', full_text).strip()
    return full_text

def preprocess_and_save(input_path="data/esg_corpus.csv", output_path="data/esg_corpus.csv"):
    """
    Loads a CSV, cleans the 'text' column,
    and saves the result to a new CSV file.
    Returns the path to the processed file.
    """
    try:
        df = pd.read_csv(input_path)
        if 'text' not in df.columns:
            raise ValueError("CSV must have a 'text' column.")
            
        df['text'] = df['text'].apply(clean_markdown_text)
        
        # Drop rows where cleaned text is empty
        df = df[df['text'].str.strip() != '']
        
        # Save all columns including the new 'text' one
        df.to_csv(output_path, index=False)
        
        return output_path
    except FileNotFoundError:
        raise FileNotFoundError(f"Error: Input file not found at {input_path}")
    except Exception as e:
        raise RuntimeError(f"An error occurred during preprocessing: {e}")
```

## 📁 `train_esg_tapt.py`

```python
import pandas as pd
import os
import sys
from sentence_transformers import SentenceTransformer, InputExample, losses
from torch.utils.data import DataLoader

def train_model(data_path="data/esg_corpus.csv"):
    """
    Fine-tunes a SentenceTransformer model using Task-Adaptive Pretraining (TAPT).
    """
    if not os.path.exists(data_path):
        print(f"Error: Data file not found at {data_path}")
        sys.exit(1)

    df = pd.read_csv(data_path)
    if 'text' not in df.columns:
        print("Error: CSV must have a 'text' column.")
        sys.exit(1)

    sentences = df['text'].dropna().tolist()
    print(f"Loaded {len(sentences)} ESG documents for TAPT.")

    examples = [InputExample(texts=[s, s]) for s in sentences]
    
    model_name = "sentence-transformers/all-MiniLM-L6-v2"
    model = SentenceTransformer(model_name)
    print(f"Loaded base model: {model_name}")

    train_dataloader = DataLoader(examples, shuffle=True, batch_size=16)
    train_loss = losses.MultipleNegativesRankingLoss(model)

    output_path = "esg_finetuned_model"
    os.makedirs(output_path, exist_ok=True)

    model.fit(
        train_objectives=[(train_dataloader, train_loss)],
        epochs=1,  # Keep it short for Gradio demo
        warmup_steps=100,
        show_progress_bar=True,
        output_path=output_path
    )

    print(f"Fine-tuned ESG model saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    # If a file path is provided as a command-line argument, use it
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
        train_model(input_file)
    else:
        # Otherwise, use the default path
        train_model()
```

## 📁 `train_finetune.py`

```python
# train_finetune.py
# Script to fine-tune a SentenceTransformer model on pre-generated ESG triplets.

import pandas as pd
from sentence_transformers import SentenceTransformer, InputExample, losses
from torch.utils.data import DataLoader
from create_triplets import create_triplets # Import the function

# --- File Paths ---
TRIPLETS_PATH = "data/esg_triplets.csv"
OUTPUT_MODEL_PATH = "./fine_tuned_esg_model"

# --- Training Parameters ---
BASE_MODEL = "all-MiniLM-L6-v2"
TRAIN_BATCH_SIZE = 16
NUM_EPOCHS = 4
LEARNING_RATE = 2e-5

def fine_tune_model():
    """
    Main function to fine-tune the model using pre-generated triplets.
    """
    print("--- Starting ESG Fine-Tuning ---")

    # Load a pre-trained SentenceTransformer model
    model = SentenceTransformer(BASE_MODEL)
    
    try:
        triplets_df = pd.read_csv(TRIPLETS_PATH)
        train_examples = [InputExample(texts=[row['anchor'], row['positive'], row['negative']]) for _, row in triplets_df.iterrows()]
    except FileNotFoundError:
        print(f"Info: Triplets file not found at {TRIPLETS_PATH}. Generating it now...")
        create_triplets() # Generate the triplets
        try:
            triplets_df = pd.read_csv(TRIPLETS_PATH)
            train_examples = [InputExample(texts=[row['anchor'], row['positive'], row['negative']]) for _, row in triplets_df.iterrows()]
        except FileNotFoundError:
            print(f"Error: Failed to generate or find triplets file at {TRIPLETS_PATH}. Aborting.")
            return
        
    if not train_examples:
        print("No training examples found. Aborting fine-tuning.")
        return

    # Create a DataLoader
    train_dataloader = DataLoader(train_examples, shuffle=True, batch_size=TRAIN_BATCH_SIZE)
    
    # Define the loss function. MultipleNegativesRankingLoss is great for triplets.
    train_loss = losses.MultipleNegativesRankingLoss(model)
    
    # Fine-tune the model
    print(f"Starting training for {NUM_EPOCHS} epochs...")
    model.fit(
        train_objectives=[(train_dataloader, train_loss)],
        epochs=NUM_EPOCHS,
        warmup_steps=100,
        optimizer_params={'lr': LEARNING_RATE},
        output_path=OUTPUT_MODEL_PATH,
        show_progress_bar=True
    )
    
    print(f"--- Fine-tuning complete. Model saved to {OUTPUT_MODEL_PATH} ---")
    print(f"To use this model, update FINE_TUNED_MODEL_PATH in app.py to '{OUTPUT_MODEL_PATH}'.")

if __name__ == "__main__":
    fine_tune_model()
```

## 📁 `xai_utils.py`

```python
import shap
import torch
import numpy as np
import matplotlib.pyplot as plt
from transformers import AutoModelForSequenceClassification, AutoTokenizer

def get_token_importance(model, tokenizer, text):
    """
    Calculates token importance using SHAP.
    """
    # Placeholder implementation
    return {"token_importance": "Not yet implemented."}

def get_attention_maps(model, tokenizer, text):
    """
    Generates attention heatmaps for a given text.
    """
    # Placeholder implementation
    return {"attention_maps": "Not yet implemented."}

def get_aspect_wise_explanation(shap_values, aspects):
    """
    Aggregates SHAP values by ontology aspect.
    """
    # Placeholder implementation
    return {"aspect_wise_explanation": "Not yet implemented."}

def get_confidence_calibration_diagram(model, texts, labels):
    """
    Creates a confidence calibration diagram.
    """
    # Placeholder implementation
    return {"confidence_calibration": "Not yet implemented."}

def run_xai_analysis(model_path, text1, text2):
    """
    Runs the full XAI analysis pipeline.
    """
    # tokenizer = AutoTokenizer.from_pretrained(model_path)
    # model = AutoModelForSequenceClassification.from_pretrained(model_path)

    # token_importance = get_token_importance(model, tokenizer, text1)
    # attention_maps = get_attention_maps(model, tokenizer, text1)

    # For now, returning placeholders
    analysis_results = {
        "token_importance": "Not yet implemented",
        "attention_maps": "Not yet implemented",
        "aspect_wise_explanation": "Not yet implemented.",
        "confidence_calibration": "Not yet implemented."
    }
    return analysis_results
```
