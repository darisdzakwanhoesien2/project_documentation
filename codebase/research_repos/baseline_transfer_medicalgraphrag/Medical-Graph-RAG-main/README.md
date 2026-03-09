# Medical-Graph-RAG
We build a Graph RAG System specifically for the medical domain.

Check our paper here: https://arxiv.org/abs/2408.04187

## Demo
a docker demo is here: https://hub.docker.com/repository/docker/jundewu/medrag-post/general
 
Use it by: docker run -it --rm --storage-opt size=10G -p 7860:7860 \ -e OPENAI_API_KEY= your_key -e NCBI_API_KEY= your_key medrag-post

this demo used web-based searches on PubMed instead of locally storing medical papers and textbooks to detour the license wall.

## Quick Start (Baseline: a simple Graph RAG pipeline on medical data)
1. conda env create -f medgraphrag.yml

2. export OPENAI_API_KEY = your OPENAI_API_KEY

3. python run.py -simple True (now using ./dataset_ex/report_0.txt as RAG doc, "What is the main symptom of the patient?" as the prompt, change the prompt in run.py as you like.)

## Build from scratch (Complete Graph RAG flow in the paper)

### About the dataset
#### Paper Datasets
**Top-level Private data (user-provided)**: we used [MIMIC IV dataset](https://physionet.org/content/mimiciv/3.0/) as the private data.

**Medium-level Books and Papers**: We used MedC-K as the medium-level data. The dataset sources from [S2ORC](https://github.com/allenai/s2orc). Only those papers with PubMed IDs are deemed as medical-related and used during pretraining. The book is listed in this repo as [MedicalBook.xlsx](https://github.com/MedicineToken/Medical-Graph-RAG/blob/main/MedicalBook.xlsx), due to licenses, we cannot release raw content. For reproducing, pls buy and process the books.

**Bottom-level Dictionary data**: We used [Unified Medical Language System (UMLS)](https://www.nlm.nih.gov/research/umls/index.html) as the bottom level data. To access it, you'll need to create an account and apply for usage. It is free and approval is typically fast.

In the code, we use the 'trinity' argument to enable the hierarchy graph linking function. If set to True, you must also provide a 'gid' (graph ID) to specify which graphs the top-level should link to. UMLS is largely structured as a graph, so minimal effort is required to construct it. However, MedC-K must be constructed as graph data. There are several methods you can use, such as the approach we used to process the top-level in this repo (open-source LLMs are recommended to keep costs down), or you can opt for non-learning-based graph construction algorithms (faster, cheaper, and generally noisier)

#### Example Datasets
Recognizing that accessing and processing all the data mentioned may be challenging, we are working to provide simpler example dataset to demonstrate functionality. Currently, we are using the mimic_ex [here](https://huggingface.co/datasets/Morson/mimic_ex) here as the Top-level data, which is the processed smaller dataset derived from MIMIC. For Medium-level and Bottom-level data, we are in the process of identifying suitable alternatives to simplify the implementation, welcome for any recommendations.

### 1. Prepare the environment, Neo4j and LLM
1. conda env create -f medgraphrag.yml


2. prepare neo4j and LLM (using ChatGPT here for an example), you need to export:

export OPENAI_API_KEY = your OPENAI_API_KEY

export NEO4J_URL= your NEO4J_URL

export NEO4J_USERNAME= your NEO4J_USERNAME

export NEO4J_PASSWORD= your NEO4J_PASSWORD

### 2. Construct the graph (use "mimic_ex" dataset as an example)
1. Download mimic_ex [here](https://huggingface.co/datasets/Morson/mimic_ex), put that under your data path, like ./dataset/mimic_ex

2. python run.py -dataset mimic_ex -data_path ./dataset/mimic_ex(where you put the dataset) -grained_chunk -ingraphmerge -construct_graph

### 3. Model Inference
1. put your prompt to ./prompt.txt

2. python run.py -dataset mimic_ex -data_path ./dataset/mimic_ex(where you put the dataset) -inference

## Transferring MedGraphRAG Algorithm to ESG News, ESG Compliance (GRI/SDG), and Sustainability Reports

The following table outlines how to adapt the MedGraphRAG framework, originally developed for medical applications, to the ESG domain, focusing on ESG News, ESG Compliance (Global Reporting Initiative and Sustainable Development Goals), and Sustainability Reports.

| MedGraphRAG Component | Modifications for ESG Domain | Implementation Details |
|----------------------|------------------------------|-----------------------|
| 1. Medical Graph Construction: Semantic Document Chunking | Adapt chunking to handle ESG-related documents (e.g., news articles, sustainability reports, GRI/SDG disclosures). Modify semantic consistency prompts to focus on ESG themes (e.g., environmental impact, social responsibility, governance practices). Account for diverse document formats (e.g., PDFs for sustainability reports, unstructured news text). Data Sources: ESG News (e.g., ESG Today, Reuters ESG), Sustainability Reports (e.g., corporate ESG reports), GRI/SDG disclosures (e.g., GRI-based reports, UN SDG progress reports). Process: - Segment documents into paragraphs based on line breaks or section headers (e.g., GRI 1: Foundation, SDG goal sections). - Use a sliding window ((w = 5)) to assess semantic consistency with an ESG-specific LLM prompt (e.g., “Does this paragraph discuss environmental, social, or governance topics?”). - Ensure chunk size respects LLM token limits ((\operatorname{Max}(\mathcal{L}^G))). - Example: For a sustainability report, chunk sections like “Climate Strategy” or “Stakeholder Engagement” separately. Tools: Use NLP libraries (e.g., spaCy, NLTK) for preprocessing; adapt OpenAI’s text-embedding-3-large for semantic similarity. References: GRI Standards for modular structure, SDG frameworks for goal-specific segmentation. | See above |
| 1. Medical Graph Construction: Entities Extraction | Redefine entities to represent ESG concepts (e.g., carbon emissions, diversity policies, compliance metrics). Align entity types with GRI Standards and SDG frameworks instead of UMLS. Include context relevant to ESG stakeholders (e.g., investors, regulators). Entity Definition: - Name (na): e.g., “Carbon Footprint Reduction,” “Board Diversity.” - Type (t_y): Align with GRI topics (e.g., GRI 305: Emissions, GRI 405: Diversity) or SDG goals (e.g., SDG 13: Climate Action, SDG 5: Gender Equality). - Context (cx): Summarize the entity’s role in the document (e.g., “Company X reduced emissions by 20% in 2024 per GRI 305-5”). Process: - Use an LLM ((\mathcal{L}_{\text{ent}}^G)) with ESG-specific prompts to extract entities from chunks. - Example: From a news article, extract “Green Bond Issuance” with type “SDG 7: Affordable and Clean Energy” and context “Equinix raised $375M for sustainable data centers.” - Validate entities against GRI/SDG taxonomies for accuracy. Tools: Pretrained LLMs fine-tuned on ESG corpora; GRI/SDG ontologies for type mapping. References: GRI Standards, SDG targets, ESG News examples. | See above |
| 1. Medical Graph Construction: Triple Linking | Replace medical sources with ESG-specific repositories. Link user ESG data (e.g., corporate sustainability reports) to authoritative ESG sources (e.g., GRI reports, SDG case studies) and standardized taxonomies (e.g., ISSB, SASB). Use ESG-specific embeddings for similarity-based linking. RepoGraph Structure: - Bottom Layer: Standardized ESG taxonomies (e.g., ISSB Standards, SASB, GRI Universal Standards). - Upper Layer: Authoritative ESG sources (e.g., GRI reports, SDG progress reports, ESG news archives like ESG Today). Process: - Extract entities ((E^1)) from user ESG data (e.g., sustainability reports). - Link (E^1) to entities ((E^2)) from ESG sources (e.g., GRI case studies) and ((E^3)) from taxonomies (e.g., ISSB climate disclosure rules) using cosine similarity on embeddings ((\phi(C_e))). - Example: Link “Company X’s Net-Zero Target” ((E^1)) to “SBTi Net-Zero Standard” ((E^2)) and “ISSB S2: Climate-related Disclosures” ((E^3)). - Annotate links as “TheReferenceOf” to ensure traceability. Tools: Use text-embedding-3-large for embeddings; integrate ISSB/SASB APIs for taxonomy access. References: ISSB Standards, GRI framework, ESG news. | See above |
| 2. Graph Organization and Summarization | Use ESG-specific tags based on GRI Standards, SDG goals, and sustainability themes. Cluster graphs by ESG pillars (Environmental, Social, Governance) and subcategories (e.g., Emissions, Labor Practices, Anti-Corruption). Tag Structure: - Top Layer: Broad ESG pillars (e.g., Environmental, Social, Governance). - Middle Layers: GRI topics (e.g., GRI 302: Energy, GRI 403: Occupational Health) or SDG goals (e.g., SDG 12: Responsible Consumption). - Bottom Layer: Specific metrics (e.g., “Scope 1 Emissions,” “Gender Pay Gap”). Process: - Summarize graphs using ESG tags via iterative clustering based on tag similarity. - Example: Cluster a sustainability report’s entities under “GRI 305: Emissions” or “SDG 13: Climate Action.” - Store summarized graphs for efficient indexing during retrieval. Tools: Graph databases (e.g., Neo4j) for storage; clustering algorithms (e.g., k-means on embeddings). References: GRI Standards, SDG framework. | See above |
| 3. Query Response Retrieval: U-Retrieval (Top-down Precise Retrieval) | Adapt query tag generation to ESG-specific queries (e.g., “What is Company X’s GRI compliance status?”). Modify retrieval to prioritize ESG metrics and compliance data. Ensure retrieved entities align with GRI/SDG standards for credibility. Process: - Generate query tags ((T_Q)) using an LLM (e.g., tags like “GRI 305,” “SDG 7”). - Navigate the ESG tag hierarchy from broad (e.g., Environmental) to specific (e.g., Scope 2 Emissions). - Retrieve top 60 entities based on similarity ((\operatorname{sim}(\phi(Q), \phi(C_e)))). - Gather 16-hop neighbors to form a subgraph ((G_r)) with entities and relationships. - Generate initial response using entity names and relationships. Example Query: “What are Company X’s sustainability achievements in 2025?” - Retrieved entities: “Green Bond Issuance,” “Carbon Neutrality Goal.” - Response: “Company X issued $375M in green bonds for sustainable data centers (SDG 7) and achieved a 20% emissions reduction (GRI 305-5).” Tools: LLM for tag generation; graph traversal algorithms. References: GRI Standards, SDG goals, ESG news. | See above |
| 3. Query Response Retrieval: U-Retrieval (Bottom-up Response Refinement) | Refines responses by moving up the medical tag hierarchy, integrating higher-level tags to adjust the response across 4–6 layers. Refine responses using ESG tag hierarchy, focusing on broader ESG pillars and stakeholder perspectives. Ensure responses comply with GRI/SDG reporting principles (e.g., transparency, materiality). Process: - Start with the initial response from top-down retrieval. - Move up the tag hierarchy (e.g., from “GRI 305: Emissions” to “Environmental”). - Use higher-level tag summaries to refine the response with broader context (e.g., “Company X’s emissions reduction aligns with global carbon neutrality goals”). - Iterate across 4–6 layers, depending on the LLM. - Ensure responses include citations to GRI/SDG standards or ESG sources. Example: - Initial: “Company X reduced emissions by 20%.” - Refined: “Company X’s 20% emissions reduction (GRI 305-5) supports SDG 13 and aligns with ISSB climate disclosure standards, enhancing investor confidence.” Tools: LLM for response refinement; citation generation scripts. References: GRI principles, ISSB Standards. | See above |
| 4. Data Sources | Replace medical data with ESG-specific sources. RAG Data: Corporate sustainability reports, ESG news articles, Repository Data: GRI reports, SDG case studies, ISSB/SASB standards, ESG news archives. RAG Data: - Corporate sustainability reports (e.g., Innovent’s 2024 ESG Report). - ESG news articles (e.g., ESG Today, Reuters ESG). Repository Data: - Upper Layer: GRI case studies, SDG progress reports, ESG news archives (e.g., Datamaran Core reports). - Bottom Layer: ISSB Standards, SASB metrics, GRI Universal Standards. Access: - Public sources: ESG Today (esgtoday.com), GRI website (globalreporting.org). - APIs: ISSB/SASB for taxonomy data, Datamaran for analytics. - Example: Use Innovent’s AAA MSCI ESG rating as a case study entity. Preprocessing: Convert PDFs (sustainability reports) to text using PyPDF2; scrape news articles with BeautifulSoup. References: GRI, SDG, ISSB, ESG news. | See above |
| 5. Evaluation Metrics | Quantitative: Accuracy on medical Q&A (MultiMedQA) and fact-checking (FakeHealth/PubHealth). Qualitative: Human evaluation on pertinence, correctness, citation precision/recall, understandability. Adapt metrics to ESG-specific tasks: ESG compliance verification, sustainability report analysis, news summarization. Quantitative: Accuracy on GRI/SDG compliance checks, fact-checking ESG claims. Qualitative: Stakeholder-focused evaluation (e.g., investor, regulator perspectives). Quantitative Metrics: - Task: Verify GRI/SDG compliance (e.g., “Does Company X’s report meet GRI 305-5?”). - Metric: Accuracy (%) on binary classification (compliant/non-compliant). - Dataset: Curate a test set from GRI reports, SDG case studies, ESG news (e.g., Reuters ESG claims). - Example: Achieve >90% accuracy on verifying “Equinix’s $375M green bond aligns with SDG 7.” Qualitative Metrics: - Dimensions: Pertinence (relevance to query), Correctness (alignment with GRI/SDG), Citation Precision/Recall (accuracy/completeness of sources), Understandability (clarity for investors/regulators). - Evaluation: Conduct surveys with ESG experts (e.g., sustainability consultants) and stakeholders (e.g., investors). - Example: Score >90 on pertinence for “Summarize Company X’s 2025 sustainability achievements.” Tools: Scikit-learn for accuracy metrics; survey platforms for human evaluation. References: GRI Standards, SDG goals, ESG news for test data.

## Notes

Alignment with GRI/SDG: Ensure all components adhere to GRI principles (e.g., materiality, stakeholder inclusiveness) and SDG targets (e.g., SDG 13: Climate Action) to meet compliance requirements.
Scalability: Use cloud-based graph databases (e.g., Neo4j on AWS) to handle large ESG datasets (e.g., 15,000+ companies covered by Sustainalytics).
Real-time Updates: Integrate APIs for ESG news (e.g., Reuters ESG) and regulatory changes (e.g., ISSB updates) to keep the RepoGraph current.
Challenges: Address data gaps in private markets and non-standardized reporting, as noted by asset owners. Use AI-driven data imputation (e.g., Datamaran Core) to mitigate.
Example Use Case: Query: “What is Innovent’s ESG performance in 2024?” Response: “Innovent achieved an MSCI ESG rating of AAA, aligned with SDG 3 (Good Health), and reported 100% supplier compliance (GRI 308), per its 2024 ESG Report.”

## Acknowledgement
We are building on [CAMEL](https://github.com/camel-ai/camel), an awesome framework for construcing multi-agent pipeline.

## Cite
~~~
@article{wu2024medical,
  title={Medical Graph RAG: Towards Safe Medical Large Language Model via Graph Retrieval-Augmented Generation},
  author={Wu, Junde and Zhu, Jiayuan and Qi, Yunli},
  journal={arXiv preprint arXiv:2408.04187},
  year={2024}
}
~~~

# Additional Documentation: run.py

The `run.py` script serves as the main entry point for the Medical-Graph-RAG system. It supports multiple operational modes controlled via command-line arguments:

- `-simple`: Runs a simplified local GraphRAG pipeline using the `GraphRAG` class from `nano_graphrag`. It loads a sample medical report and performs a local query.
- `-construct_graph`: Connects to a Neo4j graph database and constructs a knowledge graph from the specified dataset. It processes files in the dataset directory, creates meta-graphs, and optionally links graphs hierarchically or merges similar nodes.
- `-inference`: Performs model inference by loading a prompt from `prompt.txt`, summarizing it, retrieving relevant graph data, and generating a response using the graph and query.

The script uses environment variables for Neo4j connection parameters (`NEO4J_URL`, `NEO4J_USERNAME`, `NEO4J_PASSWORD`) when constructing or querying the graph.

This modular design allows flexible experimentation with different stages of the Graph RAG pipeline, from simple local queries to full graph construction and inference.

Usage examples:

```bash
# Run simple local query
python run.py -simple True

# Construct graph from dataset
python run.py -construct_graph True -dataset mimic_ex -data_path ./dataset/mimic_ex

# Perform inference with prompt
python run.py -inference True
```

The script integrates multiple modules for data loading, chunking, graph creation, summarization, and retrieval, orchestrating the complete Medical-Graph-RAG workflow.

# Additional Documentation: dataloader.py

The `dataloader.py` module provides utility functions for loading data files. It currently includes:

- `load_high(datapath)`: Reads the entire content of a text file specified by `datapath` and returns it as a single string. Each line is stripped of leading/trailing whitespace and concatenated with newline characters.

This function is used in the pipeline to load medical report or prompt text files for further processing in the Graph RAG workflow.

# Additional Documentation: data_chunk.py

The `data_chunk.py` module is responsible for semantic chunking of input text documents. It leverages LangChain and a custom `AgenticChunker` class to extract meaningful propositions from paragraphs and organize them into coherent chunks.

Key components and workflow:
- Uses a pretrained proposal-indexing runnable from LangChain Hub combined with a GPT-4 model (`gpt-4-1106-preview`) for proposition extraction.
- Splits the input essay into paragraphs and extracts propositions from each paragraph.
- Aggregates all propositions and feeds them into the `AgenticChunker` which organizes and pretty prints the chunks.
- Returns the chunks as a list of strings for downstream processing.

This module is critical for breaking down complex medical texts into semantically consistent chunks suitable for graph construction and retrieval.

# Additional Documentation: creat_graph.py

The `creat_graph.py` module is responsible for constructing the knowledge graph from processed text content. It uses the Camel framework's components to create graph elements and store them in a Neo4j graph database.

Key functionality:
- `creat_metagraph(args, content, gid, n4j)`: Main function to create a meta-graph.
  - Optionally performs semantic chunking on the input content using `run_chunk`.
  - Converts each chunk or the whole content into graph elements using `UnstructuredIO` and `KnowledgeGraphAgent`.
  - Enhances graph elements by adding embeddings and graph IDs.
  - Adds the graph elements to the Neo4j graph instance.
  - Optionally merges similar nodes in the graph.
  - Adds a summary of the whole content to the graph.

This module integrates text processing, graph element creation, and graph database storage to build the knowledge graph used in the Medical-Graph-RAG system.

# Additional Documentation: summerize.py

The `summerize.py` module provides functionality to generate structured summaries from medical texts using OpenAI's GPT-4 model.

Key features:
- Defines a detailed prompt specifying categories such as anatomical structures, body functions, laboratory data, medications, problems, procedures, and more.
- Splits large input texts into token-limited chunks suitable for the GPT-4 model.
- Sends chunks in parallel to the OpenAI API to generate concise, category-based summaries.
- Returns a list of structured summary strings for downstream use.

This module is essential for extracting key medical information in a structured format to support graph summarization and retrieval in the Medical-Graph-RAG pipeline.

# Additional Documentation: retrieve.py

The `retrieve.py` module provides functionality for retrieving the most relevant graph summary based on similarity to a query summary.

Key functionality:
- `seq_ret(n4j, sumq)`: Queries all summaries stored in the Neo4j graph database.
- Compares each stored summary to the input summary query using a language model to rate similarity on a scale from 'very similar' to 'totally not similar'.
- Returns the graph ID (`gid`) of the summary with the highest similarity rating.

This module is integral to the inference process, enabling precise retrieval of relevant graph data to answer medical queries.

# Additional Documentation: utils.py

The `utils.py` module provides a collection of utility functions that support embedding generation, graph database operations, LLM interactions, and Neo4j service management.

Key functionalities include:
- Generating text embeddings using OpenAI API.
- Fetching and adding embeddings to Neo4j graph nodes.
- Adding graph IDs and embeddings to graph elements.
- Creating and linking summaries in the graph.
- Calling the LLM with system and user prompts for various tasks.
- Merging similar nodes in the graph based on embedding similarity.
- Linking references between graphs using cosine similarity.
- Generating UUIDs for graph elements.
- Verifying Neo4j credentials and analyzing Neo4j Desktop logs.
- Restarting Neo4j service on macOS via brew.

This module is essential for integrating OpenAI and Neo4j functionalities and maintaining the health of the graph database within the Medical-Graph-RAG system.
