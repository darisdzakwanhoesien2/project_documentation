# 📦 Full Code Dump — `esg_project/esg-birru`

> Auto-generated snapshot of the entire codebase

---

## 📁 `README.md`

```markdown
Below is a **full, scalable, production-ready directory structure** for your Streamlit-based certification platform **with multi-role users, Level 1 & Level 2 assessments, OCR/media verification, graph-based reasoning, and clustering by industry**.
I also include **complete JSON-based data structures** that can later be migrated to **PostgreSQL + Neo4j**.


      "email": "admin@certify.com",
      "password_hash": "HASH_ADMIN",

---

https://chatgpt.com/c/69246b65-4da8-832d-abeb-62001e2bd43b
https://esg-rating-new.streamlit.app
https://share.streamlit.io/?utm_source=streamlit&utm_medium=referral&utm_campaign=main&utm_content=-ss-streamlit-io-cloudpagehero

# ✅ **1. Project Directory Structure (Full Production-Ready Design)**

```
certify_app/
│
├── streamlit_app/
│   ├── app.py                                 # Main entry point (routing)
│   ├── pages/
│   │   ├── 01_Login.py
│   │   ├── 02_Dashboard.py
│   │   ├── 03_Company_Assessment_Level1.py
│   │   ├── 04_Company_Assessment_Level2.py
│   │   ├── 05_Document_Uploader.py
│   │   ├── 06_OCR_Processor.py
│   │   ├── 07_Media_Checker.py
│   │   ├── 08_Graph_Explorer.py
│   │   ├── 09_Reports_Level1.py
│   │   ├── 10_Reports_Level2.py
│   │   ├── 11_Aggregator_Company_Overview.py
│   │   ├── 12_Admin_Question_Editor.py
│   │   ├── 13_Admin_User_Manager.py
│   │   ├── 14_Industry_Clustering.py
│   │   └── 15_API_Diagnostics.py
│   │
│   ├── components/                             # Reusable Streamlit UI blocks
│   │   ├── auth.py
│   │   ├── cards.py
│   │   ├── layout.py
│   │   ├── charts.py
│   │   └── tables.py
│   │
│   ├── utils/
│   │   ├── auth_utils.py
│   │   ├── file_utils.py
│   │   ├── ocr_utils.py
│   │   ├── media_utils.py
│   │   ├── graph_utils.py
│   │   ├── clustering.py
│   │   └── report_generator.py
│   │
│   └── config/
│       ├── app_config.yaml
│       ├── roles_permissions.json
│       └── industry_map.json
│
├── backend/                                   # Future microservice layer
│   ├── api/
│   │   ├── auth_api.py
│   │   ├── ocr_api.py
│   │   ├── media_api.py
│   │   ├── graph_api.py
│   │   └── report_api.py
│   ├── db/
│   │   ├── json_db/                            # Initial DB (file-based)
│   │   │   ├── users.json
│   │   │   ├── companies.json
│   │   │   ├── assessments.json
│   │   │   ├── documents.json
│   │   │   ├── media_checks.json
│   │   │   ├── graph_store.json
│   │   │   └── clusters.json
│   │   ├── neo4j/                              # For future migration
│   │   │   ├── init_graph.cypher
│   │   │   └── schema.cypher
│   │   └── migrations/
│   ├── services/
│   │   ├── user_service.py
│   │   ├── assessment_service.py
│   │   ├── document_service.py
│   │   ├── ocr_service.py
│   │   ├── media_service.py
│   │   ├── graph_service.py
│   │   └── clustering_service.py
│   └── models/
│       ├── user_model.py
│       ├── company_model.py
│       ├── assessment_model.py
│       ├── ocr_result_model.py
│       ├── media_result_model.py
│       └── graph_model.py
│
├── ai_modules/
│   ├── ocr/                                   # PaddleOCR / Tesseract
│   ├── media/
│   │   ├── social_scraper/
│   │   ├── news_scraper/
│   │   ├── sentiment/
│   │   └── stance/
│   ├── graph_reasoning/
│   ├── llm_explainability/
│   └── clustering/
│
├── storage/
│   ├── uploads/
│   │   ├── raw_documents/
│   │   ├── processed_documents/
│   │   └── media_screenshots/
│   ├── cache/
│   └── logs/
│       ├── access.log
│       ├── ocr.log
│       └── media_checker.log
│
├── tests/
│   ├── test_api.py
│   ├── test_graph.py
│   ├── test_ocr.py
│   ├── test_media.py
│   ├── test_clustering.py
│   └── test_streamlit_pages.py
│
├── requirements.txt
├── Dockerfile
└── README.md
```

---

# ✅ **2. Multi-Role Access Structure**

### Roles

```
Admin
Company
Company_Aggregator
Auditor / Certifier
```

### Permissions (example)

```
Admin:
  - manage_users
  - edit_questions
  - view_all_reports

Company:
  - submit_assessment
  - upload_documents
  - view_own_reports

Company_Aggregator:
  - view_company_status
  - download_company_reports

Auditor:
  - verify_documents
  - run_level2_checks
  - generate_final_report
```

---

# ✅ **3. Data Structure (JSON → scalable DB)**

Below are **fully defined schemas** for the system.

---

## **3.1 User JSON Structure**

```json
{
  "id": "user_124",
  "role": ["Company", "Company_Aggregator"],
  "email": "contact@acme.com",
  "password_hash": "HASHED_PASSWORD",
  "company_id": "comp_001",
  "created_at": "2025-11-24T10:00:00Z"
}
```

---

## **3.2 Company Structure**

```json
{
  "id": "comp_001",
  "name": "ACME Manufacturing",
  "industry": "Manufacturing",
  "address": "123 Road, Finland",
  "created_at": "2025-11-24T10:00:00Z",
  "certification_status": {
    "level1": "completed",
    "level2": "in_progress"
  }
}
```

---

## **3.3 Assessment Structure**

Each company has many assessments.

```json
{
  "assessment_id": "assess_1003",
  "company_id": "comp_001",
  "level": 1,
  "question_id": "Q-14",
  "question_type": "multiple_choice",
  "answer": ["Option A", "Option D"],
  "score": 0.82,
  "submitted_at": "2025-11-24T09:12:00Z",
  "reviewer": null,
  "linked_documents": ["doc_201", "doc_202"],
  "explainability": {
    "llm_reasoning": "The selected options indicate strong compliance.",
    "graph_relations": ["node_21 -> node_88"]
  }
}
```

---

## **3.4 Document Upload Structure**

```json
{
  "doc_id": "doc_201",
  "company_id": "comp_001",
  "assessment_id": "assess_1003",
  "filename": "ISO9001_certificate.pdf",
  "file_path": "/uploads/raw_documents/comp_001/",
  "ocr_status": "processed",
  "ocr_result_id": "ocr_224",
  "uploaded_at": "2025-11-24T10:20:00Z"
}
```

---

## **3.5 OCR Results**

```json
{
  "ocr_id": "ocr_224",
  "doc_id": "doc_201",
  "extracted_text": "This certifies that ACME ...",
  "named_entities": [
    { "type": "ORG", "value": "ACME" },
    { "type": "DATE", "value": "2023-08-22" }
  ],
  "confidence_score": 0.91,
  "processed_at": "2025-11-24T10:22:10Z"
}
```

---

## **3.6 Media Checker Structure**

```json
{
  "media_id": "media_509",
  "company_id": "comp_001",
  "platform": "news",
  "source_url": "https://example.com/article",
  "content_text": "ACME faces investigation for ...",
  "sentiment": -0.6,
  "stance": "negative",
  "relevance_score": 0.72,
  "verified_date": "2025-11-24T11:05:00Z"
}
```

Supports **Twitter/X, Facebook, LinkedIn, Reddit, Local News APIs**.

---

## **3.7 Graph Database JSON (pre-Neo4j)**

```json
{
  "nodes": [
    { "id": "node_21", "type": "Company", "name": "ACME" },
    { "id": "node_88", "type": "Document", "name": "ISO9001" }
  ],
  "edges": [
    {
      "source": "node_21",
      "target": "node_88",
      "relation": "HAS_DOCUMENT"
    }
  ]
}
```

---

## **3.8 Cluster Structure (by Industry)**

```json
{
  "industry": "Manufacturing",
  "clusters": [
    {
      "cluster_id": "mfg_cluster_01",
      "description": "High compliance, strong documentation",
      "companies": ["comp_001", "comp_005"],
      "centroid_features": {
        "avg_level1_score": 0.83,
        "avg_level2_score": 0.79,
        "media_risk": 0.12
      }
    }
  ]
}
```

---

# ✅ **4. How the Certification Pipeline Works**

### **Level 1**

✔ Company answers questions
✔ Auto-score
✔ Store in JSON
✔ Generate explainability (LLM)
✔ Level 1 Report

---

### **Level 2**

✔ Company uploads evidence
✔ OCR
✔ News/Social media scraping (1–2 years)
✔ Media sentiment, stance, fact-checking
✔ Graph linking (Company → Document → Risk)
✔ Industry clustering
✔ Level 2 Explainability
✔ Final certification report

---

# ✅ **5. Want me to generate ALL .py files?**

I can generate:

✔ `app.py` (Streamlit router)
✔ Full `pages/*.py` page code
✔ Data access layer
✔ JSON read/write functions
✔ Graph ingestion scripts
✔ OCR/Media utils
✔ Auto-report generator (Level 1 + Level 2)

Just tell me:

**“Generate me the entire backend code”**
or
**“Start with app.py + Login page”**

I can deliver everything in clean, production-ready style.

👉 Next: Batch 4?

Batch 4 can include:

🔥 Migration-ready SQL schema (PostgreSQL)
🔥 Migration-ready Neo4j graph schema
🔥 API endpoint designs for each dataset
🔥 Full example queries (Cypher, SQL, Streamlit functions)# esg-birru

Yes — and this is a **very good move**. Turning this into a **research-based production system** means you need a **clear Research Question (RQ) → Method → Artifact → Evaluation** workflow that *directly maps* to your existing ESG product pipeline.

Below is a **clean, thesis-ready Research Question Workflow**, aligned with **ABSA, explainability, neuro-symbolic ESG scoring, and SME constraints**.

---

## 1️⃣ Core Research Framing (Big Picture)

### 🎯 Research Objective (High-level)

> To design and evaluate an **explainable, evidence-aware ESG scoring system for SMEs** that balances **practical deployability** with **scientific rigor**, using **self-assessment, document verification, and external media intelligence**.

This naturally decomposes into **modular research questions**, each corresponding to **your flowchart phases**.

---

## 2️⃣ Research Question Hierarchy (Mapped to Your System)

### 🧠 RQ0 — Foundational (System-Level)

**RQ0:**

> *How can ESG assessment for SMEs be operationalized into a scalable, explainable, and verifiable AI system without requiring full ESG disclosures?*

This justifies:

* SMEs
* Progressive tiers (Basic → Pro)
* Hybrid AI (rules + NLP)

---

## 3️⃣ Phase-wise Research Question Workflow

---

## 🔹 Phase 1 — ESG Framework & Question Design (2.x)

### **RQ1 — ESG Question Design**

> **RQ1:** *What ESG questions and indicators best balance coverage, simplicity, and verifiability for SME self-assessment?*

**Method**

* Literature review (GRI, SASB, SME ESG studies)
* Indicator reduction
* Expert-informed question clustering

**Artifact**

* 30-question ESG schema
* E/S/G-balanced indicator set

**Evaluation**

* Coverage vs redundancy analysis
* Expert validation
* Mapping completeness to ESG standards

---

### **RQ2 — Self-Declared ESG Reliability**

> **RQ2:** *How reliable are self-declared ESG responses when no documentary evidence is available?*

**Method**

* Self-assessment scoring
* Conservative weighting
* Missing-data penalties

**Artifact**

* **Basic ESG Score**
* Confidence labels (Low)

**Evaluation**

* Sensitivity analysis
* False-positive risk estimation
* Score stability under uncertainty

---

## 🔹 Phase 2 — Evidence & NLP Integration (3.x)

![Image](https://obata.com/wp-content/uploads/2023/11/O_7_Steps_ESG-Process-1024x1024.png)

![Image](https://www.mdpi.com/sustainability/sustainability-15-12731/article_deploy/html/images/sustainability-15-12731-g001.png)

![Image](https://miro.medium.com/v2/resize%3Afit%3A1200/1%2A6Z0RV1aLsXVsYDlVRLJ1iA.png)

---

### **RQ3 — Evidence-Based Score Improvement**

> **RQ3:** *To what extent does document-based verification improve ESG score accuracy and confidence compared to self-declared assessments?*

**Method**

* OCR + document parsing
* Question–evidence matching
* Confidence scoring

**Artifact**

* Evidence-backed ESG indicators
* Per-question confidence scores

**Evaluation**

* Score delta (Basic vs Pro)
* Evidence coverage ratio
* Confidence gain metrics

---

### **RQ4 — Media & External Signal Validation**

> **RQ4:** *Can external media signals detect inconsistencies or risks not captured by self-reported ESG data?*

**Method**

* News & social media crawling
* ESG ABSA + sentiment classification
* Contradiction detection

**Artifact**

* Media-derived risk flags
* External sentiment indicators

**Evaluation**

* Contradiction detection accuracy
* Risk recall vs false alarms
* Temporal alignment analysis

---

### **RQ5 — Explainability in ESG NLP**

> **RQ5:** *How can explainable NLP techniques increase transparency and trust in ESG scoring for non-technical SME stakeholders?*

**Method**

* Aspect-level explanations
* Evidence traceability
* Rule-based justifications

**Artifact**

* Per-question explanations
* Highlighted text spans
* Decision rationales

**Evaluation**

* Explainability usefulness survey
* Human interpretability scoring
* Error analysis with explanations

---

## 🔹 Phase 3 — Hybrid / Neuro-Symbolic Scoring (3.3.1)

### **RQ6 — Neuro-Symbolic ESG Reasoning**

> **RQ6:** *Does integrating symbolic rules with neural ESG classification improve robustness and auditability of ESG scores?*

**Method**

* Rule constraints (e.g., contradiction penalties)
* Neural ESG classifiers
* Logical consistency checks

**Artifact**

* Hybrid ESG score
* Rule-trigger logs

**Evaluation**

* Logical consistency rate
* Reduction of incoherent scores
* Audit trace completeness

---

## 🔹 Phase 4 — User-Centric Explainability & UX (4.x)

### **RQ7 — Decision Support & Recommendations**

> **RQ7:** *Can explainable ESG feedback and actionable suggestions improve SME engagement and ESG readiness?*

**Method**

* Score-based suggestion generation
* What-if analysis
* UX explanation panels

**Artifact**

* Improvement suggestions
* ESG roadmap

**Evaluation**

* User comprehension scores
* Perceived usefulness
* Engagement metrics

---

## 🔹 Phase 5 — Business & Financial Relevance (5.x)

### **RQ8 — ESG-to-Risk Translation**

> **RQ8:** *How effectively can ESG signals be translated into credit and risk indicators for SMEs?*

**Method**

* ESG → risk feature mapping
* Penalization for governance/media risks

**Artifact**

* ESG-adjusted risk score
* Credit-relevant features

**Evaluation**

* Correlation with known risk proxies
* Feature importance analysis

---

## 4️⃣ Research Question → System Mapping (Summary Table)

| Research Question | System Component      |
| ----------------- | --------------------- |
| RQ1               | ESG question design   |
| RQ2               | Basic ESG score       |
| RQ3               | Document verification |
| RQ4               | Media intelligence    |
| RQ5               | Explainability layer  |
| RQ6               | Neuro-symbolic logic  |
| RQ7               | Recommendation engine |
| RQ8               | ESG → credit mapping  |

---

## 5️⃣ Thesis-Ready Contribution Statement

You can safely claim **multiple contributions**:

1. A **progressive ESG scoring framework** for SMEs
2. A **question-centric, evidence-aware ESG pipeline**
3. An **explainable ESG NLP architecture**
4. A **neuro-symbolic ESG reasoning layer**
5. A **production-ready research system**, not a toy model

---

## 6️⃣ What I Can Do Next (Highly Recommended)

I can now:

* Convert this into **thesis Chapter 3 (Methodology)**
* Create a **Research Workflow Mermaid diagram**
* Define **formal hypotheses (H1–H6)**
* Design **evaluation datasets & metrics tables**
* Write **academic-style RQ justifications**

If this is for a thesis, the **next best step** is:
👉 **Turn RQs into hypotheses + evaluation plan**

Just say the word.

Great question — at this point your system is **no longer just an app**, it’s a **research-grade socio-technical framework**. Below is a **proper academic research framing** that aligns with what you’ve already built (multi-role ESG certification, evidence-based validation, OCR/media checking, explainability, graph modeling).

I’ll structure this like a **methods section + proposal**, so it’s directly usable for:

* a thesis
* a conference/workshop paper
* a grant / PhD proposal
* or a research-based product justification

---

## 1️⃣ Research Problem Statement

> **Problem:**
> Existing ESG certification and rating systems are often:

* opaque (black-box scores),
* biased toward large firms,
* weakly grounded in verifiable evidence,
* and poorly adapted for SMEs and dynamic regulatory environments.

Most systems rely on **self-reported questionnaires** or **manual audits**, which are:

* costly,
* slow,
* inconsistent,
* and vulnerable to greenwashing.

👉 **Research gap:**
There is no unified, **evidence-grounded, explainable, graph-based ESG certification framework** that integrates:

* structured self-assessment,
* document-level verification,
* external media scrutiny,
* role-based governance,
* and transparent scoring logic.

Your system directly targets this gap.

---

## 2️⃣ High-level Research Aim

> **To design, implement, and evaluate an explainable, evidence-driven ESG certification framework that integrates self-assessment, document verification, media intelligence, and graph-based reasoning for trustworthy sustainability evaluation.**

---

## 3️⃣ Core Research Questions (RQs)

### **RQ1 — Framework Design**

**How can ESG certification be modeled as a multi-layer, evidence-grounded system rather than a static questionnaire-based score?**

* Focus: system architecture, levels (L1 vs L2), governance
* Output: conceptual + technical framework

---

### **RQ2 — Evidence & Verification**

**To what extent does document-level and media-based verification improve the reliability of ESG self-assessments?**

* Compare:

  * self-reported answers only (Level 1)
  * vs evidence-supported answers (Level 2)

---

### **RQ3 — Explainability**

**How can explainability be operationalized in ESG certification to support trust, auditability, and regulatory compliance?**

* Explain:

  * why a score was assigned
  * which evidence influenced it
  * what risks or gaps remain

---

### **RQ4 — Graph-based Modeling**

**How can graph-based representations enhance ESG reasoning, traceability, and cross-entity analysis?**

* Nodes: companies, questions, documents, media items, risks
* Edges: supports, contradicts, relates_to, verified_by

---

### **RQ5 — Industry Sensitivity**

**How does industry-aware clustering affect ESG performance interpretation and benchmarking?**

* Avoids “one-size-fits-all” ESG scoring
* Enables sector-adjusted comparisons

---

### **RQ6 — Governance & Roles**

**How do role-based interactions (company, auditor, aggregator, admin) influence data quality and certification outcomes?**

* Multi-actor accountability
* Separation of powers

---

## 4️⃣ Research Objectives (Concrete & Measurable)

### **O1 — System Design**

Design a **two-level ESG certification framework**:

* Level 1: structured self-assessment
* Level 2: evidence-validated assessment

---

### **O2 — Evidence Integration**

Develop pipelines for:

* document ingestion,
* OCR-based information extraction,
* media/news screening,
* evidence-to-claim linking.

---

### **O3 — Explainability Layer**

Implement explainability mechanisms that:

* trace scores back to evidence,
* surface uncertainty and risk,
* provide actionable improvement suggestions.

---

### **O4 — Graph Representation**

Model ESG certification as a **knowledge graph** enabling:

* traceability,
* reasoning,
* cross-company comparison.

---

### **O5 — Empirical Evaluation**

Empirically evaluate:

* score stability,
* disagreement reduction,
* detection of inconsistencies or greenwashing signals.

---

## 5️⃣ Hypotheses (Testable)

### **H1 — Evidence Improves Reliability**

> ESG scores supported by document and media evidence show **lower variance** and **higher inter-rater agreement** than self-reported scores alone.

**Metric ideas:**

* score variance
* Cohen’s Kappa between auditors
* revision rate after audit

---

### **H2 — Explainability Increases Trust**

> Explainable ESG reports increase perceived trustworthiness and usability among stakeholders.

**Metric ideas:**

* user trust survey
* task completion time
* qualitative feedback coding

---

### **H3 — Graph-based Modeling Improves Detection**

> Graph-based ESG representations improve the detection of inconsistencies and risk signals compared to flat tabular models.

**Metric ideas:**

* contradiction detection rate
* manual audit findings overlap
* false positive / false negative rates

---

### **H4 — Industry-aware Clustering Matters**

> Industry-adjusted ESG benchmarking leads to significantly different performance interpretations compared to global scoring.

**Metric ideas:**

* rank changes across clusters
* score normalization error
* within-industry variance

---

### **H5 — Media Signals Add Predictive Value**

> External media and social signals provide early indicators of ESG risks not captured in self-assessments.

**Metric ideas:**

* lead time between media signal and assessment downgrade
* correlation with later regulatory or reputational events

---

## 6️⃣ Methodology

### **6.1 System Development (Design Science Research)**

You are effectively doing **Design Science Research (DSR)**:

1. Problem identification (ESG opacity, greenwashing)
2. Artifact design (your platform)
3. Implementation (Streamlit + JSON → graph)
4. Evaluation (quantitative + qualitative)

This aligns well with IS / HCI / AI governance research.

---

### **6.2 Data Sources**

* **Internal**

  * Self-assessment answers
  * Uploaded documents
  * OCR-extracted text
  * Certification lifecycle logs

* **External**

  * News articles (1–2 year window)
  * Social media posts
  * Industry benchmarks

---

### **6.3 Processing Pipeline**

1. Questionnaire → structured claims
2. Documents → OCR → extracted evidence
3. Media → sentiment / ESG tagging
4. Evidence linking → claim validation
5. Graph construction
6. Scoring + explainability generation

---

### **6.4 Graph Modeling**

**Nodes**

* Company
* Question
* Answer
* Document
* Media Item
* Risk
* Industry

**Edges**

* answers
* supported_by
* contradicted_by
* mentions
* belongs_to_industry
* verified_by

This enables:

* traversal-based explanations
* impact analysis
* dependency tracing

---

## 7️⃣ Evaluation Metrics

### **Technical Metrics**

* OCR accuracy
* evidence coverage ratio
* contradiction detection rate
* processing latency

---

### **Scoring Metrics**

* score stability over time
* revision frequency
* cross-auditor agreement

---

### **Explainability Metrics**

* trace depth (steps from score → evidence)
* explanation completeness
* user comprehension scores

---

### **Governance Metrics**

* role interaction frequency
* audit intervention rate
* certification lifecycle duration

---

## 8️⃣ Expected Contributions

### **Theoretical**

* A formalized model of **evidence-based ESG certification**
* Integration of explainable AI and sustainability governance

---

### **Methodological**

* Graph-based ESG evaluation methodology
* Multi-source verification pipeline

---

### **Practical**

* SME-accessible ESG certification
* Transparent alternative to black-box ratings
* Tool for regulators, investors, aggregators

---

## 9️⃣ Positioning (Very Important)

You can position this as:

* **AI for Sustainability**
* **Explainable AI (XAI)**
* **Computational Social Responsibility**
* **Digital Governance Systems**
* **Greenwashing Detection**
* **Knowledge Graphs for ESG**

This fits venues like:

* ACM FAccT
* AAAI/ICWSM workshops
* Sustainability / CSR journals
* Information Systems conferences
* AI governance tracks

---

## 10️⃣ Next (if you want)

I can next:

* map these RQs directly to **your existing code modules**
* help you write a **methods section** (LaTeX-ready)
* design an **experimental setup**
* formalize the **graph schema**
* convert this into a **PhD proposal outline**

Just tell me which direction you want to go.
```

## 📁 `backend/db/json_db/assessments_level1.json`

```json
{
  "assessments_level1": [
    {
      "assessment_id": "assess_acme_L1_001",
      "company_id": "comp_001",
      "level": 1,
      "question_id": "Q01",
      "question_text": "Does your company have an ESG policy?",
      "question_type": "multiple_choice",
      "answer": ["Yes"],
      "score": 1.0,
      "submitted_at": "2025-11-21T13:30:00Z",
      "linked_documents": ["doc_acme_001"],
      "explainability": {
        "llm_reasoning": "Company claims to have an ESG policy in place.",
        "graph_relations": ["comp_001 -> ESG_Policy_Doc"]
      }
    },
    {
      "assessment_id": "assess_acme_L1_002",
      "company_id": "comp_001",
      "level": 1,
      "question_id": "Q02",
      "question_type": "essay",
      "answer": "We aim to reduce carbon emissions by 30% by 2030.",
      "score": 0.9,
      "submitted_at": "2025-11-21T13:45:00Z",
      "linked_documents": ["doc_acme_002"],
      "explainability": {
        "llm_reasoning": "Target matches industry expectations.",
        "graph_relations": ["comp_001 -> Carbon_Strategy_Doc"]
      }
    },
    {
      "assessment_id": "assess_skytech_L1_001",
      "company_id": "comp_003",
      "level": 1,
      "question_id": "Q01",
      "answer": ["No"],
      "score": 0.3,
      "submitted_at": "2025-11-22T10:20:00Z",
      "linked_documents": [],
      "explainability": {
        "llm_reasoning": "No documented ESG framework.",
        "graph_relations": ["comp_003 -> MISSING_POLICY"]
      }
    }
  ]
}
```

## 📁 `backend/db/json_db/assessments_level2.json`

```json
{
  "level2_assessments": [
    {
      "assessment_id": "assess_acme_L2_001",
      "company_id": "comp_001",
      "level": 2,
      "linked_level1": "assess_acme_L1_001",
      "evidence_documents": ["doc_acme_001", "doc_acme_supp_003"],
      "verification_steps": [
        {
          "step": "OCR Verification",
          "status": "verified",
          "confidence": 0.92,
          "ocr_result_id": "ocr_acme_001"
        },
        {
          "step": "Cross-media validation",
          "status": "consistent",
          "media_ids": ["media_acme_002"]
        },
        {
          "step": "Human Auditor Check",
          "status": "approved",
          "auditor_id": "user_comp_01_aud",
          "comments": "Document is authentic and up to date."
        }
      ],
      "final_score": 0.88,
      "explainability": {
        "llm_summary": "Evidence confirms existence of formal ESG policy and supporting documentation.",
        "graph_paths": [
          "comp_001 -> ESG_Policy_Doc -> Verified_By_OCR",
          "comp_001 -> Media_Positive_Event"
        ]
      },
      "completed_at": "2025-11-23T16:10:00Z"
    },
    {
      "assessment_id": "assess_skytech_L2_001",
      "company_id": "comp_003",
      "level": 2,
      "linked_level1": "assess_skytech_L1_001",
      "evidence_documents": ["doc_skytech_incident_001"],
      "verification_steps": [
        {
          "step": "OCR Verification",
          "status": "verified",
          "confidence": 0.78,
          "ocr_result_id": "ocr_skytech_001"
        },
        {
          "step": "Cross-media validation",
          "status": "contradictory",
          "media_ids": ["media_skytech_001"]
        },
        {
          "step": "Human Auditor Check",
          "status": "flagged",
          "auditor_id": "user_admin_01",
          "comments": "Incident document raises compliance concerns."
        }
      ],
      "final_score": 0.42,
      "explainability": {
        "llm_summary": "Multiple negative news sources confirm emission violations.",
        "graph_paths": [
          "comp_003 -> Emission_Violation_Doc -> Risk_Event",
          "comp_003 -> Negative_News_Cluster"
        ]
      },
      "completed_at": "2025-11-24T09:45:00Z"
    }
  ]
}
```

## 📁 `backend/db/json_db/audit_logs.json`

```json
{
  "audit_logs": [
    {
      "id": "log_001",
      "user_id": "user_comp_01_aud",
      "action": "approved_level2",
      "target_id": "assess_acme_L2_001",
      "timestamp": "2025-11-23T16:11:12Z"
    },
    {
      "id": "log_002",
      "user_id": "user_admin_01",
      "action": "flagged_document",
      "target_id": "assess_skytech_L2_001",
      "timestamp": "2025-11-24T09:46:30Z"
    }
  ]
}
```

## 📁 `backend/db/json_db/certification_lifecycle.json`

```json
{
  "certification_lifecycle": [
    "NOT_STARTED",
    "LEVEL1_IN_PROGRESS",
    "LEVEL1_COMPLETED",
    "LEVEL2_IN_PROGRESS",
    "LEVEL2_PENDING_AUDIT",
    "LEVEL2_COMPLETED",
    "CERTIFIED",
    "CERTIFIED_WITH_CONDITIONS",
    "NOT_CERTIFIED"
  ]
}
```

## 📁 `backend/db/json_db/certification_rules.json`

```json
{
  "scoring_rules": {
    "level1": {
      "weights": {
        "policy_completeness": 0.35,
        "transparency": 0.25,
        "targets_clarity": 0.20,
        "overall_compliance": 0.20
      },
      "passing_threshold": 0.60
    },
    "level2": {
      "weights": {
        "evidence_quality": 0.40,
        "media_consistency": 0.30,
        "audit_approval": 0.20,
        "graph_risk_score": 0.10
      },
      "passing_threshold": 0.70
    },
    "final_certification": {
      "rules": [
        {
          "conditions": {
            "level1_min": 0.70,
            "level2_min": 0.75,
            "risk_level": "low"
          },
          "result": "Certified"
        },
        {
          "conditions": {
            "level1_min": 0.60,
            "level2_min": 0.60,
            "risk_level": "medium"
          },
          "result": "Certified with Conditions"
        },
        {
          "conditions": {
            "risk_level": "high"
          },
          "result": "Not Certified"
        }
      ]
    }
  }
}
```

## 📁 `backend/db/json_db/clusters.json`

```json
{
  "industry_clusters": [
    {
      "industry": "Manufacturing",
      "companies": [
        "comp_001"
      ],
      "centroid_score": 0.95
    },
    {
      "industry": "Food & Agriculture",
      "companies": [
        "comp_002"
      ],
      "centroid_score": 0.0
    },
    {
      "industry": "Transportation",
      "companies": [
        "comp_003"
      ],
      "centroid_score": 0.3
    }
  ]
}
```

## 📁 `backend/db/json_db/companies.json`

```json
{
  "companies": [
    {
      "id": "comp_001",
      "name": "ACME Manufacturing",
      "industry": "Manufacturing",
      "address": "ACME Road, Finland",
      "certification_status": {
        "level1": "completed",
        "level2": "in_progress"
      }
    },
    {
      "id": "comp_002",
      "name": "FreshFarm Foods",
      "industry": "Food & Agriculture",
      "address": "Market Street, Helsinki",
      "certification_status": {
        "level1": "not_started",
        "level2": "not_started"
      }
    },
    {
      "id": "comp_003",
      "name": "SkyTech Mobility",
      "industry": "Transportation",
      "address": "Industrial Road, Tampere",
      "certification_status": {
        "level1": "completed",
        "level2": "completed"
      }
    }
  ]
}
```

## 📁 `backend/db/json_db/documents.json`

```json
{
  "documents": [
    {
      "doc_id": "doc_acme_001",
      "company_id": "comp_001",
      "assessment_id": "assess_acme_L1_001",
      "filename": "ESG_policy.pdf",
      "file_path": "certify_app/storage/uploads/comp_001/ESG_policy.pdf",
      "ocr_status": "processed",
      "ocr_result_id": "ocr_acme_001"
    },
    {
      "doc_id": "doc_acme_002",
      "company_id": "comp_001",
      "assessment_id": "assess_acme_L1_002",
      "filename": "Carbon_Strategy_2030.pdf",
      "file_path": "certify_app/storage/uploads/comp_001/Carbon_Strategy_2030.pdf",
      "ocr_status": "processed",
      "ocr_result_id": "ocr_acme_002"
    },
    {
      "doc_id": "doc_acme_supp_003",
      "company_id": "comp_001",
      "assessment_id": "assess_acme_L2_001",
      "filename": "ACME_ESG_Audit_2024.pdf",
      "file_path": "/uploads/comp_001/ACME_ESG_Audit_2024.pdf",
      "ocr_status": "processed",
      "ocr_result_id": "ocr_acme_003"
    },
    {
      "doc_id": "doc_skytech_incident_001",
      "company_id": "comp_003",
      "assessment_id": "assess_skytech_L2_001",
      "filename": "SkyTech_Emission_Notice_2023.pdf",
      "file_path": "/uploads/comp_003/SkyTech_Emission_Notice_2023.pdf",
      "ocr_status": "processed",
      "ocr_result_id": "ocr_skytech_001"
    }
  ]
}
```

## 📁 `backend/db/json_db/graph_store.json`

```json
{
  "graph": {
    "nodes": [
      { "id": "n_comp_001", "type": "Company", "name": "ACME Manufacturing" },
      { "id": "n_doc_001", "type": "Document", "name": "ESG Policy" },
      { "id": "n_doc_002", "type": "Document", "name": "Carbon Strategy" },
      { "id": "n_comp_003", "type": "Company", "name": "SkyTech Mobility" },
      { "id": "n_comp_001", "type": "Company", "name": "ACME Manufacturing" },
      { "id": "n_doc_003", "type": "Document", "name": "ACME ESG Audit 2024" },
      { "id": "n_risk_none", "type": "Risk", "name": "Low ESG Risk" },
      { "id": "n_comp_003", "type": "Company", "name": "SkyTech Mobility" },
      { "id": "n_doc_004", "type": "Document", "name": "SkyTech Emission Notice" },
      { "id": "n_risk_high", "type": "Risk", "name": "High Emission Violation Risk" }
    ],
    "edges": [
      { "source": "n_comp_001", "target": "n_doc_001", "relation": "HAS_DOCUMENT" },
      { "source": "n_comp_001", "target": "n_doc_002", "relation": "HAS_DOCUMENT" },
      { "source": "n_comp_003", "target": "MISSING_POLICY", "relation": "HAS_ISSUE" },
      { "source": "n_comp_001", "target": "n_doc_003", "relation": "HAS_EVIDENCE" },
      { "source": "n_doc_003", "target": "n_risk_none", "relation": "INDICATES_RISK" },
      { "source": "n_comp_003", "target": "n_doc_004", "relation": "HAS_EVIDENCE" },
      { "source": "n_doc_004", "target": "n_risk_high", "relation": "INDICATES_RISK" }
    ]
  }
}
```

## 📁 `backend/db/json_db/industry.json`

```json
{
  "industry_clusters": [
    {
      "industry": "Manufacturing",
      "cluster_id": "mfg_cluster_high",
      "companies": ["comp_001"],
      "attributes": {
        "avg_level1_score": 0.95,
        "avg_media_sentiment": 0.30
      }
    },
    {
      "industry": "Transportation",
      "cluster_id": "trans_cluster_risk",
      "companies": ["comp_003"],
      "attributes": {
        "avg_level1_score": 0.30,
        "avg_media_sentiment": -0.75
      }
    }
  ]
}
```

## 📁 `backend/db/json_db/industry_benchmarks.json`

```json
{
  "benchmarks": [
    {
      "industry": "Manufacturing",
      "avg_level1_score": 0.72,
      "avg_level2_score": 0.68,
      "avg_media_sentiment": 0.10,
      "risk_thresholds": {
        "low": 0.7,
        "medium": 0.5,
        "high": 0.3
      }
    },
    {
      "industry": "Transportation",
      "avg_level1_score": 0.65,
      "avg_level2_score": 0.55,
      "avg_media_sentiment": -0.20,
      "risk_thresholds": {
        "low": 0.75,
        "medium": 0.45,
        "high": 0.2
      }
    }
  ]
}
```

## 📁 `backend/db/json_db/media_checks.json`

```json
{
  "media_checks": [
    {
      "media_id": "media_acme_001",
      "company_id": "comp_001",
      "platform": "news",
      "source_url": "https://example.com/acme-safety-incident",
      "content_text": "ACME faced a minor safety incident...",
      "sentiment": -0.2,
      "stance": "neutral",
      "relevance_score": 0.65,
      "verified_date": "2025-11-22T11:00:00Z"
    },
    {
      "media_id": "media_acme_002",
      "company_id": "comp_001",
      "platform": "twitter",
      "source_url": "https://twitter.com/post123",
      "content_text": "ACME announces ambitious carbon targets!",
      "sentiment": 0.8,
      "stance": "positive",
      "relevance_score": 0.72,
      "verified_date": "2025-11-23T10:00:00Z"
    },
    {
      "media_id": "media_skytech_001",
      "company_id": "comp_003",
      "platform": "news",
      "source_url": "https://example.com/skytech-emission-violation",
      "content_text": "SkyTech Mobility fined for emission violations.",
      "sentiment": -0.75,
      "stance": "negative",
      "relevance_score": 0.88,
      "verified_date": "2025-11-21T15:00:00Z"
    },
    {
      "media_id": "media_acme_003",
      "company_id": "comp_001",
      "platform": "news",
      "source_url": "https://news.com/acme-award",
      "content_text": "ACME wins sustainability award.",
      "sentiment": 0.9,
      "stance": "positive",
      "relevance_score": 0.88,
      "verified_date": "2025-11-22T17:30:00Z"
    },
    {
      "media_id": "media_skytech_002",
      "company_id": "comp_003",
      "platform": "twitter",
      "source_url": "https://twitter.com/skytech_scandal",
      "content_text": "New details emerge about SkyTech emission falsification.",
      "sentiment": -0.9,
      "stance": "negative",
      "relevance_score": 0.91,
      "verified_date": "2025-11-23T12:00:00Z"
    }
  ]
}
```

## 📁 `backend/db/json_db/ocr_results.json`

```json
{
  "ocr_results": [
    {
      "ocr_id": "ocr_acme_001",
      "doc_id": "doc_acme_001",
      "extracted_text": "ACME ESG Policy version 2023...",
      "named_entities": [
        { "type": "ORG", "value": "ACME Manufacturing" },
        { "type": "DATE", "value": "2023" }
      ],
      "confidence_score": 0.95
    },
    {
      "ocr_id": "ocr_acme_002",
      "doc_id": "doc_acme_002",
      "extracted_text": "Carbon reduction target: 30% by 2030...",
      "named_entities": [
        { "type": "PERCENT", "value": "30%" },
        { "type": "DATE", "value": "2030" }
      ],
      "confidence_score": 0.88
    },
    {
      "ocr_id": "ocr_acme_003",
      "doc_id": "doc_acme_supp_003",
      "extracted_text": "ACME ESG audit report, validated by third-party...",
      "named_entities": [
        { "type": "ORG", "value": "ACME" },
        { "type": "DATE", "value": "2024" }
      ],
      "confidence_score": 0.94
    },
    {
      "ocr_id": "ocr_skytech_001",
      "doc_id": "doc_skytech_incident_001",
      "extracted_text": "Notice: SkyTech Mobility exceeded emission limits...",
      "named_entities": [
        { "type": "ORG", "value": "SkyTech Mobility" },
        { "type": "EVENT", "value": "Emission Violation" }
      ],
      "confidence_score": 0.78
    }
  ]
}
```

## 📁 `backend/db/json_db/report_templates.json`

```json
{
  "report_templates": {
    "level1": {
      "sections": [
        "Company Overview",
        "Assessment Summary",
        "Score Breakdown",
        "LLM Explainability",
        "Document Links"
      ]
    },
    "level2": {
      "sections": [
        "Evidence Verification Summary",
        "OCR + Media Analysis",
        "Risk Graph Explanation",
        "Auditor Comments",
        "Final Score",
        "Certification Recommendation"
      ]
    }
  }
}
```

## 📁 `backend/db/json_db/risk_profiles.json`

```json
{
  "risk_profiles": [
    {
      "company_id": "comp_001",
      "risk_level": "low",
      "score": 0.82,
      "explanation": "Strong evidence, positive media trends."
    },
    {
      "company_id": "comp_003",
      "risk_level": "high",
      "score": 0.28,
      "explanation": "Negative media cluster and verified violation documents."
    }
  ]
}
```

## 📁 `backend/db/json_db/risk_timeseries.json`

```json
{
  "risk_timeseries": [
    {
      "company_id": "comp_001",
      "timeline": [
        { "date": "2025-01-01", "risk_score": 0.60 },
        { "date": "2025-06-01", "risk_score": 0.72 },
        { "date": "2025-10-01", "risk_score": 0.81 },
        { "date": "2025-11-24", "risk_score": 0.82 }
      ]
    },
    {
      "company_id": "comp_003",
      "timeline": [
        { "date": "2025-01-01", "risk_score": 0.50 },
        { "date": "2025-06-01", "risk_score": 0.40 },
        { "date": "2025-10-01", "risk_score": 0.29 },
        { "date": "2025-11-24", "risk_score": 0.28 }
      ]
    }
  ]
}
```

## 📁 `backend/db/json_db/roles_permissions.json`

```json
{
  "roles": {
    "Admin": {
      "permissions": [
        "manage_users",
        "edit_questions",
        "view_all_reports",
        "override_scores",
        "access_audit_logs"
      ]
    },
    "Company": {
      "permissions": [
        "submit_assessment",
        "upload_documents",
        "view_own_reports"
      ]
    },
    "Company_Aggregator": {
      "permissions": [
        "view_group_company_status",
        "download_company_reports"
      ]
    },
    "Auditor": {
      "permissions": [
        "verify_documents",
        "run_level2_checks",
        "approve_or_flag_evidence",
        "add_audit_comments"
      ]
    }
  }
}
```

## 📁 `backend/db/json_db/users.json`

```json
{
  "users": [
    {
      "id": "user_admin_01",
      "email": "admin@certify.com",
      "password_hash": "HASH_ADMIN",
      "roles": ["Admin"],
      "company_id": null,
      "created_at": "2025-11-20T08:00:00Z"
    },
    {
      "id": "user_comp_01_mgr",
      "email": "alice@acme.com",
      "password_hash": "HASH_1",
      "roles": ["Company"],
      "company_id": "comp_001",
      "created_at": "2025-11-20T08:30:00Z"
    },
    {
      "id": "user_comp_01_aud",
      "email": "audit@acme.com",
      "password_hash": "HASH_2",
      "roles": ["Company", "Auditor"],
      "company_id": "comp_001",
      "created_at": "2025-11-20T08:40:00Z"
    },
    {
      "id": "user_aggregator_01",
      "email": "group-lead@megagroup.com",
      "password_hash": "HASH_3",
      "roles": ["Company_Aggregator"],
      "company_id": "group_mega",
      "created_at": "2025-11-21T09:00:00Z"
    },
    {
      "id": "user_comp_02_mgr",
      "email": "ben@freshfarm.com",
      "password_hash": "HASH_4",
      "roles": ["Company"],
      "company_id": "comp_002",
      "created_at": "2025-11-21T10:00:00Z"
    }
  ]
}
```

## 📁 `data/birru_research_framework.json`

```json
{
  "research_questions": [
    {
      "id": "RQ1",
      "title": "Evidence-Based ESG Certification",
      "question": "How can ESG certification be modeled as a multi-level, evidence-grounded framework rather than a purely self-reported questionnaire?"
    },
    {
      "id": "RQ2",
      "title": "Verification & Reliability",
      "question": "To what extent does document-level and media-based verification improve the reliability of ESG self-assessments?"
    },
    {
      "id": "RQ3",
      "title": "Explainability & Transparency",
      "question": "How can explainable mechanisms be integrated into ESG certification to support trust, auditability, and regulatory compliance?"
    },
    {
      "id": "RQ4",
      "title": "Graph-Based Reasoning",
      "question": "How can graph-based representations enhance ESG reasoning, traceability, and cross-company analysis?"
    },
    {
      "id": "RQ5",
      "title": "Industry Sensitivity",
      "question": "How does industry-aware clustering affect ESG performance interpretation and benchmarking?"
    }
  ],

  "objectives": [
    {
      "id": "O1",
      "text": "Design a two-level ESG certification framework (self-assessment and evidence-validated)"
    },
    {
      "id": "O2",
      "text": "Integrate document and media verification into ESG assessment workflows"
    },
    {
      "id": "O3",
      "text": "Develop explainable ESG scoring and reporting mechanisms"
    },
    {
      "id": "O4",
      "text": "Model ESG certification using graph-based representations"
    },
    {
      "id": "O5",
      "text": "Enable industry-aware ESG benchmarking and clustering"
    }
  ],

  "methodology": [
    {
      "id": "M1",
      "label": "Self-Assessment Design",
      "description": "Design structured ESG self-assessment questions with single, multiple, and essay-based responses."
    },
    {
      "id": "M2",
      "label": "Document Verification",
      "description": "Collect supporting documents and apply OCR to extract verifiable ESG evidence."
    },
    {
      "id": "M3",
      "label": "Media Screening",
      "description": "Analyze news and social media signals over a 1–2 year window to identify ESG-related risks."
    },
    {
      "id": "M4",
      "label": "Scoring & Normalization",
      "description": "Aggregate self-assessment and evidence signals into normalized ESG scores."
    },
    {
      "id": "M5",
      "label": "Explainability Layer",
      "description": "Generate traceable explanations linking scores to evidence, risks, and gaps."
    },
    {
      "id": "M6",
      "label": "Graph Construction",
      "description": "Construct a knowledge graph linking companies, questions, documents, media, and risks."
    },
    {
      "id": "M7",
      "label": "Industry Clustering",
      "description": "Cluster companies by industry to enable sector-adjusted ESG benchmarking."
    }
  ],

  "hypotheses": [
    {
      "id": "H1",
      "text": "Evidence-supported ESG assessments exhibit lower score variance than self-reported assessments alone"
    },
    {
      "id": "H2",
      "text": "Explainable ESG reports increase perceived trust and usability among stakeholders"
    },
    {
      "id": "H3",
      "text": "Graph-based ESG representations improve the detection of inconsistencies and risk signals"
    },
    {
      "id": "H4",
      "text": "Industry-aware ESG clustering significantly alters ESG performance interpretation"
    }
  ],

  "metrics": {
    "reliability": [
      "Score_Variance",
      "Inter_Rater_Agreement",
      "Revision_Frequency"
    ],
    "explainability": [
      "Trace_Depth",
      "Explanation_Completeness",
      "User_Comprehension_Score"
    ],
    "risk_detection": [
      "Contradiction_Detection_Rate",
      "Media_Risk_Lead_Time"
    ],
    "benchmarking": [
      "Within_Industry_Variance",
      "Cross_Industry_Rank_Shift"
    ]
  },

  "connections": [
    { "source": "RQ1", "target": "O1" },
    { "source": "RQ2", "target": "O2" },
    { "source": "RQ3", "target": "O3" },
    { "source": "RQ4", "target": "O4" },
    { "source": "RQ5", "target": "O5" },

    { "source": "O1", "target": "M1" },
    { "source": "O2", "target": "M2" },
    { "source": "O2", "target": "M3" },
    { "source": "O3", "target": "M4" },
    { "source": "O3", "target": "M5" },
    { "source": "O4", "target": "M6" },
    { "source": "O5", "target": "M7" },

    { "source": "M4", "target": "H1" },
    { "source": "M5", "target": "H2" },
    { "source": "M6", "target": "H3" },
    { "source": "M7", "target": "H4" },

    { "source": "H1", "target": "Score_Variance" },
    { "source": "H1", "target": "Inter_Rater_Agreement" },
    { "source": "H2", "target": "User_Comprehension_Score" },
    { "source": "H3", "target": "Contradiction_Detection_Rate" },
    { "source": "H4", "target": "Cross_Industry_Rank_Shift" }
  ]
}
```

## 📁 `data/research_framework.json`

```json
{
  "research_questions": [
    {
      "id": "RQ1",
      "title": "Sentence-Level ESG Consistency",
      "question": "How consistent are large language models in extracting ESG-relevant sentences from the same disclosure documents?"
    },
    {
      "id": "RQ2",
      "title": "Aspect–Sentiment–Tone Distributions",
      "question": "How do sentiment and tone distributions vary across ESG aspect categories at the sentence level?"
    },
    {
      "id": "RQ3",
      "title": "Tone Bias and Imbalance",
      "question": "Do LLMs exhibit systematic tone bias (e.g., overuse of commitments versus outcomes) across ESG categories?"
    },
    {
      "id": "RQ4",
      "title": "Grounding and Hallucination",
      "question": "To what extent are extracted ESG sentences grounded in the original source documents?"
    },
    {
      "id": "RQ5",
      "title": "Explainable Aspect Clustering",
      "question": "Can manual, ontology-driven aspect clustering improve interpretability without sacrificing sentence-level traceability?"
    }
  ],

  "objectives": [
    {
      "id": "O1",
      "text": "Evaluate inter-model consistency in ESG sentence extraction and labeling"
    },
    {
      "id": "O2",
      "text": "Analyze sentence-level sentiment and tone distributions across ESG aspects"
    },
    {
      "id": "O3",
      "text": "Detect and quantify tone imbalance and annotation bias"
    },
    {
      "id": "O4",
      "text": "Ensure grounding fidelity of ESG sentences to source documents"
    },
    {
      "id": "O5",
      "text": "Develop auditable, ontology-driven aspect clustering for ESG narratives"
    }
  ],

  "methodology": [
    {
      "id": "M1",
      "label": "Sentence Extraction",
      "description": "Extract ESG-relevant sentences from disclosure documents using multiple LLMs."
    },
    {
      "id": "M2",
      "label": "Ontology Normalization",
      "description": "Normalize extracted sentences into predefined ESG aspect, sentiment, and tone ontologies."
    },
    {
      "id": "M3",
      "label": "Distribution Analysis",
      "description": "Compute global and conditional distributions of aspects, sentiment, and tone."
    },
    {
      "id": "M4",
      "label": "Minimum-Tone Analysis",
      "description": "Identify sparsity and imbalance using minimum-tone metrics across aspect–sentiment groups."
    },
    {
      "id": "M5",
      "label": "Grounding Audit",
      "description": "Verify that extracted ESG sentences are present in the original source text."
    },
    {
      "id": "M6",
      "label": "Model Comparison",
      "description": "Compare sentence coverage and labeling agreement across multiple LLMs."
    },
    {
      "id": "M7",
      "label": "Manual Aspect Clustering",
      "description": "Cluster fine-grained aspects into auditable, human-defined thematic groups."
    }
  ],

  "hypotheses": [
    {
      "id": "H1",
      "text": "Different LLMs produce significantly different ESG sentence coverage on identical documents"
    },
    {
      "id": "H2",
      "text": "Certain ESG aspects are systematically associated with dominant tones such as commitments over outcomes"
    },
    {
      "id": "H3",
      "text": "Grounding audits reveal non-trivial rates of hallucinated or weakly grounded ESG sentences"
    },
    {
      "id": "H4",
      "text": "Manual ontology-driven aspect clustering improves interpretability of ESG narratives without reducing traceability"
    }
  ],

  "metrics": {
    "coverage": [
      "Sentence_Coverage_Rate",
      "Aspect_Coverage_Distribution",
      "Missing_Sentence_Rate"
    ],
    "distribution": [
      "Aspect_Frequency",
      "Sentiment_Balance",
      "Tone_Balance",
      "Tone_Entropy"
    ],
    "grounding": [
      "Grounded_Rate",
      "Hallucination_Rate",
      "Partial_Match_Rate"
    ],
    "agreement": [
      "Sentence_Overlap_Jaccard",
      "Label_Agreement_Rate",
      "Tone_Divergence_Score"
    ]
  },

  "connections": [
    { "source": "RQ1", "target": "O1" },
    { "source": "RQ2", "target": "O2" },
    { "source": "RQ3", "target": "O3" },
    { "source": "RQ4", "target": "O4" },
    { "source": "RQ5", "target": "O5" },

    { "source": "O1", "target": "M1" },
    { "source": "O1", "target": "M6" },
    { "source": "O2", "target": "M2" },
    { "source": "O2", "target": "M3" },
    { "source": "O3", "target": "M4" },
    { "source": "O4", "target": "M5" },
    { "source": "O5", "target": "M7" },

    { "source": "M6", "target": "H1" },
    { "source": "M4", "target": "H2" },
    { "source": "M5", "target": "H3" },
    { "source": "M7", "target": "H4" },

    { "source": "H1", "target": "Sentence_Coverage_Rate" },
    { "source": "H1", "target": "Sentence_Overlap_Jaccard" },
    { "source": "H2", "target": "Tone_Balance" },
    { "source": "H2", "target": "Tone_Entropy" },
    { "source": "H3", "target": "Hallucination_Rate" },
    { "source": "H4", "target": "Label_Agreement_Rate" }
  ]
}
```

## 📁 `data.json`

```json
{
  "data_paths": {
    "root": "certify_app/backend/db/json_db/",
    "users": "certify_app/backend/db/json_db/users.json",
    "companies": "certify_app/backend/db/json_db/companies.json",
    "assessments_level1": "certify_app/backend/db/json_db/assessments_level1.json",
    "assessments_level2": "certify_app/backend/db/json_db/assessments_level2.json",
    "documents": "certify_app/backend/db/json_db/documents.json",
    "ocr_results": "certify_app/backend/db/json_db/ocr_results.json",
    "media_checks": "certify_app/backend/db/json_db/media_checks.json",
    "graph": "certify_app/backend/db/json_db/graph_store.json",
    "industry_clusters": "certify_app/backend/db/json_db/clusters.json",
    "risk_profiles": "certify_app/backend/db/json_db/risk_profiles.json",
    "benchmarks": "certify_app/backend/db/json_db/industry_benchmarks.json",
    "audit_trails": "certify_app/backend/db/json_db/audit_logs.json"
  }
}
```

## 📁 `data_structure.md`

```markdown

Below is a **full, scalable, production-ready directory structure** for your Streamlit-based certification platform **with multi-role users, Level 1 & Level 2 assessments, OCR/media verification, graph-based reasoning, and clustering by industry**.
I also include **complete JSON-based data structures** that can later be migrated to **PostgreSQL + Neo4j**.

---

# ✅ **1. Project Directory Structure (Full Production-Ready Design)**

```
certify_app/
│
├── streamlit_app/
│   ├── app.py                                 # Main entry point (routing)
│   ├── pages/
│   │   ├── 01_Login.py
│   │   ├── 02_Dashboard.py
│   │   ├── 03_Company_Assessment_Level1.py
│   │   ├── 04_Company_Assessment_Level2.py
│   │   ├── 05_Document_Uploader.py
│   │   ├── 06_OCR_Processor.py
│   │   ├── 07_Media_Checker.py
│   │   ├── 08_Graph_Explorer.py
│   │   ├── 09_Reports_Level1.py
│   │   ├── 10_Reports_Level2.py
│   │   ├── 11_Aggregator_Company_Overview.py
│   │   ├── 12_Admin_Question_Editor.py
│   │   ├── 13_Admin_User_Manager.py
│   │   ├── 14_Industry_Clustering.py
│   │   └── 15_API_Diagnostics.py
│   │
│   ├── components/                             # Reusable Streamlit UI blocks
│   │   ├── auth.py
│   │   ├── cards.py
│   │   ├── layout.py
│   │   ├── charts.py
│   │   └── tables.py
│   │
│   ├── utils/
│   │   ├── auth_utils.py
│   │   ├── file_utils.py
│   │   ├── ocr_utils.py
│   │   ├── media_utils.py
│   │   ├── graph_utils.py
│   │   ├── clustering.py
│   │   └── report_generator.py
│   │
│   └── config/
│       ├── app_config.yaml
│       ├── roles_permissions.json
│       └── industry_map.json
│
├── backend/                                   # Future microservice layer
│   ├── api/
│   │   ├── auth_api.py
│   │   ├── ocr_api.py
│   │   ├── media_api.py
│   │   ├── graph_api.py
│   │   └── report_api.py
│   ├── db/
│   │   ├── json_db/                            # Initial DB (file-based)
│   │   │   ├── users.json
│   │   │   ├── companies.json
│   │   │   ├── assessments.json
│   │   │   ├── documents.json
│   │   │   ├── media_checks.json
│   │   │   ├── graph_store.json
│   │   │   └── clusters.json
│   │   ├── neo4j/                              # For future migration
│   │   │   ├── init_graph.cypher
│   │   │   └── schema.cypher
│   │   └── migrations/
│   ├── services/
│   │   ├── user_service.py
│   │   ├── assessment_service.py
│   │   ├── document_service.py
│   │   ├── ocr_service.py
│   │   ├── media_service.py
│   │   ├── graph_service.py
│   │   └── clustering_service.py
│   └── models/
│       ├── user_model.py
│       ├── company_model.py
│       ├── assessment_model.py
│       ├── ocr_result_model.py
│       ├── media_result_model.py
│       └── graph_model.py
│
├── ai_modules/
│   ├── ocr/                                   # PaddleOCR / Tesseract
│   ├── media/
│   │   ├── social_scraper/
│   │   ├── news_scraper/
│   │   ├── sentiment/
│   │   └── stance/
│   ├── graph_reasoning/
│   ├── llm_explainability/
│   └── clustering/
│
├── storage/
│   ├── uploads/
│   │   ├── raw_documents/
│   │   ├── processed_documents/
│   │   └── media_screenshots/
│   ├── cache/
│   └── logs/
│       ├── access.log
│       ├── ocr.log
│       └── media_checker.log
│
├── tests/
│   ├── test_api.py
│   ├── test_graph.py
│   ├── test_ocr.py
│   ├── test_media.py
│   ├── test_clustering.py
│   └── test_streamlit_pages.py
│
├── requirements.txt
├── Dockerfile
└── README.md
```

---

# ✅ **2. Multi-Role Access Structure**

### Roles

```
Admin
Company
Company_Aggregator
Auditor / Certifier
```

### Permissions (example)

```
Admin:
  - manage_users
  - edit_questions
  - view_all_reports

Company:
  - submit_assessment
  - upload_documents
  - view_own_reports

Company_Aggregator:
  - view_company_status
  - download_company_reports

Auditor:
  - verify_documents
  - run_level2_checks
  - generate_final_report
```

---

# ✅ **3. Data Structure (JSON → scalable DB)**

Below are **fully defined schemas** for the system.

---

## **3.1 User JSON Structure**

```json
{
  "id": "user_124",
  "role": ["Company", "Company_Aggregator"],
  "email": "contact@acme.com",
  "password_hash": "HASHED_PASSWORD",
  "company_id": "comp_001",
  "created_at": "2025-11-24T10:00:00Z"
}
```

---

## **3.2 Company Structure**

```json
{
  "id": "comp_001",
  "name": "ACME Manufacturing",
  "industry": "Manufacturing",
  "address": "123 Road, Finland",
  "created_at": "2025-11-24T10:00:00Z",
  "certification_status": {
    "level1": "completed",
    "level2": "in_progress"
  }
}
```

---

## **3.3 Assessment Structure**

Each company has many assessments.

```json
{
  "assessment_id": "assess_1003",
  "company_id": "comp_001",
  "level": 1,
  "question_id": "Q-14",
  "question_type": "multiple_choice",
  "answer": ["Option A", "Option D"],
  "score": 0.82,
  "submitted_at": "2025-11-24T09:12:00Z",
  "reviewer": null,
  "linked_documents": ["doc_201", "doc_202"],
  "explainability": {
    "llm_reasoning": "The selected options indicate strong compliance.",
    "graph_relations": ["node_21 -> node_88"]
  }
}
```

---

## **3.4 Document Upload Structure**

```json
{
  "doc_id": "doc_201",
  "company_id": "comp_001",
  "assessment_id": "assess_1003",
  "filename": "ISO9001_certificate.pdf",
  "file_path": "/uploads/raw_documents/comp_001/",
  "ocr_status": "processed",
  "ocr_result_id": "ocr_224",
  "uploaded_at": "2025-11-24T10:20:00Z"
}
```

---

## **3.5 OCR Results**

```json
{
  "ocr_id": "ocr_224",
  "doc_id": "doc_201",
  "extracted_text": "This certifies that ACME ...",
  "named_entities": [
    { "type": "ORG", "value": "ACME" },
    { "type": "DATE", "value": "2023-08-22" }
  ],
  "confidence_score": 0.91,
  "processed_at": "2025-11-24T10:22:10Z"
}
```

---

## **3.6 Media Checker Structure**

```json
{
  "media_id": "media_509",
  "company_id": "comp_001",
  "platform": "news",
  "source_url": "https://example.com/article",
  "content_text": "ACME faces investigation for ...",
  "sentiment": -0.6,
  "stance": "negative",
  "relevance_score": 0.72,
  "verified_date": "2025-11-24T11:05:00Z"
}
```

Supports **Twitter/X, Facebook, LinkedIn, Reddit, Local News APIs**.

---

## **3.7 Graph Database JSON (pre-Neo4j)**

```json
{
  "nodes": [
    { "id": "node_21", "type": "Company", "name": "ACME" },
    { "id": "node_88", "type": "Document", "name": "ISO9001" }
  ],
  "edges": [
    {
      "source": "node_21",
      "target": "node_88",
      "relation": "HAS_DOCUMENT"
    }
  ]
}
```

---

## **3.8 Cluster Structure (by Industry)**

```json
{
  "industry": "Manufacturing",
  "clusters": [
    {
      "cluster_id": "mfg_cluster_01",
      "description": "High compliance, strong documentation",
      "companies": ["comp_001", "comp_005"],
      "centroid_features": {
        "avg_level1_score": 0.83,
        "avg_level2_score": 0.79,
        "media_risk": 0.12
      }
    }
  ]
}
```

---

# ✅ **4. How the Certification Pipeline Works**

### **Level 1**

✔ Company answers questions
✔ Auto-score
✔ Store in JSON
✔ Generate explainability (LLM)
✔ Level 1 Report

---

### **Level 2**

✔ Company uploads evidence
✔ OCR
✔ News/Social media scraping (1–2 years)
✔ Media sentiment, stance, fact-checking
✔ Graph linking (Company → Document → Risk)
✔ Industry clustering
✔ Level 2 Explainability
✔ Final certification report

---

# ✅ **5. Want me to generate ALL .py files?**

I can generate:

✔ `app.py` (Streamlit router)
✔ Full `pages/*.py` page code
✔ Data access layer
✔ JSON read/write functions
✔ Graph ingestion scripts
✔ OCR/Media utils
✔ Auto-report generator (Level 1 + Level 2)

Just tell me:

**“Generate me the entire backend code”**
or
**“Start with app.py + Login page”**

I can deliver everything in clean, production-ready style.
```

## 📁 `fix_imports.py`

```python
import os
import re
from pathlib import Path
import shutil

PROJECT_ROOT = Path(__file__).resolve().parent
STREAMLIT_DIR = PROJECT_ROOT / "streamlit_app"
PAGES_DIR = STREAMLIT_DIR / "pages"
UTILS_DIR = STREAMLIT_DIR / "utils"

REQUIRED_INIT_FILES = [
    STREAMLIT_DIR / "__init__.py",
    PAGES_DIR / "__init__.py",
    UTILS_DIR / "__init__.py",
]

# Patterns to replace
REPLACEMENTS = {
    r"from utils\.": "from streamlit_app.utils.",
    r"import utils\.": "import streamlit_app.utils.",
    r"from data_access": "from streamlit_app.utils.data_access",
    r"import data_access": "from streamlit_app.utils import data_access",
    r"from streamlit_app\.pages\.": "from streamlit_app.pages.",
}

def ensure_init_files():
    print("🔧 Ensuring __init__.py files exist...")
    for path in REQUIRED_INIT_FILES:
        if not path.exists():
            print(f"  ➕ Creating {path}")
            path.write_text("")  # empty file
        else:
            print(f"  ✔ {path} exists")

def fix_imports_in_file(filepath: Path):
    text = filepath.read_text()
    original = text

    for pattern, replacement in REPLACEMENTS.items():
        text = re.sub(pattern, replacement, text)

    if text != original:
        backup = filepath.with_suffix(".bak")
        shutil.copy(filepath, backup)
        filepath.write_text(text)
        print(f"  ✨ Fixed imports in: {filepath}")
    else:
        print(f"  ✔ No changes needed: {filepath}")

def scan_and_fix_imports():
    print("\n🔧 Scanning for Python files...")
    for py_file in STREAMLIT_DIR.rglob("*.py"):
        if "fix_imports.py" in py_file.name:
            continue
        fix_imports_in_file(py_file)

def report_structure():
    print("\n📁 PROJECT STRUCTURE CHECK\n")
    print(f"Project root: {PROJECT_ROOT}")
    print(f"- streamlit_app exists: {STREAMLIT_DIR.exists()}")
    print(f"- pages exists:         {PAGES_DIR.exists()}")
    print(f"- utils exists:         {UTILS_DIR.exists()}")
    print("\nFiles inside streamlit_app:")
    for p in STREAMLIT_DIR.glob("*"):
        print("  -", p.name)
    print("\nPython files found:")
    for p in STREAMLIT_DIR.rglob("*.py"):
        print("  -", p)

def main():
    print("\n🚀 STARTING AUTO-FIX SCRIPT\n")
    report_structure()
    ensure_init_files()
    scan_and_fix_imports()
    print("\n✅ Auto-fix completed!")
    print("👉 Commit all changes and redeploy on Streamlit Cloud.")


if __name__ == "__main__":
    main()
```

## 📁 `fix_paths.py`

```python
import os
import re
from pathlib import Path
import shutil

PROJECT_ROOT = Path(os.getcwd())

TARGET_PATTERN = r"Path\(__file__\)\.resolve\(\)\.parents\[\d+\]"
SAFE_REPLACEMENT = "Path(os.getcwd())"

# Any additional DB path patterns to normalize
DB_PATTERNS = [
    r"Path\(__file__\)\.resolve\(\)\.parents\[\d+\]\s*/\s*['\"]backend['\"]",
]
DB_REPLACEMENT = "Path(os.getcwd()) / 'backend'"

# Which folders to scan
SCAN_DIRS = [
    PROJECT_ROOT / "streamlit_app",
    PROJECT_ROOT / "backend",
]

def backup_file(file: Path):
    backup = file.with_suffix(file.suffix + ".bak")
    shutil.copy(file, backup)
    return backup

def fix_paths_in_file(file: Path):
    text = file.read_text()
    original = text

    # Fix general __file__ path references
    text = re.sub(TARGET_PATTERN, SAFE_REPLACEMENT, text)

    # Fix backend path references
    for pattern in DB_PATTERNS:
        text = re.sub(pattern, DB_REPLACEMENT, text)

    if text != original:
        backup = backup_file(file)
        file.write_text(text)
        print(f"  ✨ Fixed + backed up: {file}  (backup: {backup})")
        return True
    else:
        print(f"  ✔ No path fixes needed: {file}")
        return False

def run():
    print("\n🚀 FIX-PATH SCRIPT — Starting\n")
    print(f"Working directory: {PROJECT_ROOT}")

    modified = 0
    scanned = 0

    for folder in SCAN_DIRS:
        print(f"\n🔍 Scanning folder: {folder}")
        for file in folder.rglob("*.py"):
            scanned += 1
            if "fix_paths.py" in file.name:
                continue
            if fix_paths_in_file(file):
                modified += 1

    print("\n=======================================")
    print("📦 FIX-PATH SUMMARY")
    print("=======================================")
    print(f"Total files scanned:   {scanned}")
    print(f"Files modified:        {modified}")
    print("---------------------------------------")
    print("Next steps:")
    print("1. Review .bak backup files if needed")
    print("2. Commit & push changes to GitHub")
    print("3. Restart your Streamlit Cloud app")
    print("=======================================\n")


if __name__ == "__main__":
    run()
```

## 📁 `project_directory.md`

```markdown
# 📦 Project Directory Structure

**Root:** `/Users/darisdzakwanhoesien/Documents/esg-birru`

  📄 README.md<br>
<details><summary>📁 backend/</summary>
  <details><summary>📁 db/</summary>
      📄 .DS_Store<br>
    <details><summary>📁 json_db/</summary>
        📄 assessments_level1.json<br>
        📄 assessments_level2.json<br>
        📄 audit_logs.json<br>
        📄 certification_lifecycle.json<br>
        📄 certification_rules.json<br>
        📄 clusters.json<br>
        📄 companies.json<br>
        📄 documents.json<br>
        📄 graph_store.json<br>
        📄 industry.json<br>
        📄 industry_benchmarks.json<br>
        📄 media_checks.json<br>
        📄 ocr_results.json<br>
        📄 report_templates.json<br>
        📄 risk_profiles.json<br>
        📄 risk_timeseries.json<br>
        📄 roles_permissions.json<br>
        📄 users.json<br>
    </details>
  </details>
</details>
  📄 data.json<br>
  📄 data_structure.md<br>
  📄 fix_imports.py<br>
  📄 fix_paths.py<br>
  📄 project_directory.md<br>
  📄 requirements.txt<br>
<details><summary>📁 streamlit_app/</summary>
    📄 __init__.py<br>
    📄 app.bak<br>
    📄 app.py<br>
    📄 app.py.bak<br>
  <details><summary>📁 pages/</summary>
      📄 01_Login.bak<br>
      📄 01_Login.py<br>
      📄 02_Dashboard.py<br>
      📄 02_Dashboard.py.bak<br>
      📄 03_Company_Assessment_Level1.bak<br>
      📄 03_Company_Assessment_Level1.py<br>
      📄 03_Company_Assessment_Level1.py.bak<br>
      📄 04_Company_Assessment_Level2.py<br>
      📄 04_Company_Assessment_Level2.py.bak<br>
      📄 05_Document_Uploader.py<br>
      📄 05_Document_Uploader.py.bak<br>
      📄 06_OCR_Processor.py<br>
      📄 06_OCR_Processor.py.bak<br>
      📄 07_Media_Checker.py<br>
      📄 07_Media_Checker.py.bak<br>
      📄 08_Graph_Explorer.py<br>
      📄 08_Graph_Explorer.py.bak<br>
      📄 09_Reports_Level1.py<br>
      📄 09_Reports_Level1.py.bak<br>
      📄 10_Reports_Level2.py<br>
      📄 10_Reports_Level2.py.bak<br>
      📄 11_Aggregator_Company_Overview.py<br>
      📄 11_Aggregator_Company_Overview.py.bak<br>
      📄 12_Admin_Question_Editor.py<br>
      📄 12_Admin_Question_Editor.py.bak<br>
      📄 13_Admin_User_Manager.py<br>
      📄 13_Admin_User_Manager.py.bak<br>
      📄 14_Industry_Clustering.py<br>
      📄 14_Industry_Clustering.py.bak<br>
      📄 15_API_Diagnostics.py<br>
      📄 15_API_Diagnostics.py.bak<br>
      📄 __init__.py<br>
  </details>
  <details><summary>📁 utils/</summary>
      📄 __init__.py<br>
      📄 auth_utils.py<br>
      📄 auth_utils.py.bak<br>
      📄 data_access.py<br>
  </details>
</details>
  📄 structure_code.py<br>
```

## 📁 `requirements.txt`

```
streamlit>=1.24
bcrypt>=4.0.1
pillow>=9.0.0
pytesseract>=0.3.10
networkx>=3.0
matplotlib>=3.5
```

## 📁 `research_space.md`

```markdown
1. https://scholar.google.com/scholar_labs/search/session/15300907423566342952?hl=en
2. https://scholar.google.com/scholar_labs/search/session/12780803193595819823?hl=en
3. https://scholar.google.com/scholar_labs/search/session/3432148878038764372?hl=en
```

## 📁 `streamlit_app/__init__.py`

```python

```

## 📁 `streamlit_app/app.py`

```python
"""
Hybrid router for Streamlit app (Option C).

Responsibilities:
- PYTHONPATH bootstrap
- Session initialization
- Role-based navigation
- Dynamic page routing
"""

# ============================================================
# 🔧 STREAMLIT BOOTSTRAP (ABSOLUTE IMPORTS FIX)
# ============================================================
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ============================================================
# STANDARD IMPORTS
# ============================================================
import streamlit as st
from importlib import import_module

from streamlit_app.utils.auth_utils import (
    ensure_session,
    is_logged_in,
    get_current_user,
    require_roles_for_page,
    logout,
)

# ============================================================
# PAGE REGISTRY
# ============================================================
PAGES = {
    "Login": "streamlit_app.pages.01_Login",
    "Dashboard": "streamlit_app.pages.02_Dashboard",
    "Assessment (Level 1)": "streamlit_app.pages.03_Company_Assessment_Level1",
    "Assessment (Level 2)": "streamlit_app.pages.04_Company_Assessment_Level2",
    "Upload Document": "streamlit_app.pages.05_Document_Uploader",
    "OCR Processor": "streamlit_app.pages.06_OCR_Processor",
    "Media Checker": "streamlit_app.pages.07_Media_Checker",
    "Graph Explorer": "streamlit_app.pages.08_Graph_Explorer",
    "Reports (L1)": "streamlit_app.pages.09_Reports_Level1",
    "Reports (L2)": "streamlit_app.pages.10_Reports_Level2",
    "Aggregator Overview": "streamlit_app.pages.11_Aggregator_Company_Overview",
    "Question Editor (Admin)": "streamlit_app.pages.12_Admin_Question_Editor",
    "User Manager (Admin)": "streamlit_app.pages.13_Admin_User_Manager",
    "Industry Clustering": "streamlit_app.pages.14_Industry_Clustering",
    "API Diagnostics": "streamlit_app.pages.15_API_Diagnostics",
}

# ============================================================
# PAGE LOADER
# ============================================================
def import_and_run(module_path: str):
    try:
        module = import_module(module_path)
        if hasattr(module, "run"):
            module.run(st)
        else:
            st.error(f"{module_path} missing run(st)")
    except Exception as e:
        st.exception(e)

# ============================================================
# MAIN
# ============================================================
def main():
    ensure_session()

    st.set_page_config(
        page_title="Certify — ESG Rating Platform",
        layout="wide",
    )

    st.title("Certify — Compliance & Certification Platform")

    # Sidebar: account
    st.sidebar.header("Account")

    if is_logged_in():
        user = get_current_user()
        st.sidebar.markdown(f"**User:** {user['email']}")
        st.sidebar.markdown(f"**Roles:** {', '.join(user['roles'])}")

        if st.sidebar.button("Logout"):
            logout()
            st.experimental_rerun()
    else:
        st.sidebar.markdown("**Not logged in**")

    # Sidebar: navigation
    st.sidebar.markdown("---")
    st.sidebar.header("Navigation")

    current_user = get_current_user()
    nav_items = [
        name for name in PAGES
        if name == "Login" or require_roles_for_page(name, current_user)
    ]

    default_index = 0 if not is_logged_in() else min(1, len(nav_items) - 1)

    choice = st.sidebar.radio("Go to", nav_items, index=default_index)

    module_path = PAGES.get(choice)
    if module_path:
        import_and_run(module_path)
    else:
        st.error("Page not found")

if __name__ == "__main__":
    main()


# """
# Hybrid router for Streamlit app (Option C).

# Responsibilities:
# - Bootstraps PYTHONPATH for Streamlit
# - Session initialization
# - Role-based navigation
# - Dynamic page routing
# """

# # ============================================================
# # 🔧 STREAMLIT BOOTSTRAP (REQUIRED)
# # ============================================================
# # Streamlit does NOT add project root to sys.path by default.
# # This makes absolute imports like `streamlit_app.utils.*` work
# # both locally and on Streamlit Cloud.

# import sys
# from pathlib import Path

# PROJECT_ROOT = Path(__file__).resolve().parents[1]
# if str(PROJECT_ROOT) not in sys.path:
#     sys.path.insert(0, str(PROJECT_ROOT))

# # ============================================================
# # STANDARD IMPORTS
# # ============================================================
# import streamlit as st
# from importlib import import_module
# import os

# from streamlit_app.utils.auth_utils import (
#     ensure_session,
#     is_logged_in,
#     get_current_user,
#     require_roles_for_page,
#     logout,
# )

# # ============================================================
# # CONFIG
# # ============================================================
# DATA_PATH = Path(os.getcwd()) / "backend" / "db" / "json_db"

# # Human-readable name → module path
# PAGES = {
#     "Login": "streamlit_app.pages.01_Login",
#     "Dashboard": "streamlit_app.pages.02_Dashboard",
#     "Assessment (Level 1)": "streamlit_app.pages.03_Company_Assessment_Level1",
#     "Assessment (Level 2)": "streamlit_app.pages.04_Company_Assessment_Level2",
#     "Upload Document": "streamlit_app.pages.05_Document_Uploader",
#     "OCR Processor": "streamlit_app.pages.06_OCR_Processor",
#     "Media Checker": "streamlit_app.pages.07_Media_Checker",
#     "Graph Explorer": "streamlit_app.pages.08_Graph_Explorer",
#     "Reports (L1)": "streamlit_app.pages.09_Reports_Level1",
#     "Reports (L2)": "streamlit_app.pages.10_Reports_Level2",
#     "Aggregator Overview": "streamlit_app.pages.11_Aggregator_Company_Overview",
#     "Question Editor (Admin)": "streamlit_app.pages.12_Admin_Question_Editor",
#     "User Manager (Admin)": "streamlit_app.pages.13_Admin_User_Manager",
#     "Industry Clustering": "streamlit_app.pages.14_Industry_Clustering",
#     "API Diagnostics": "streamlit_app.pages.15_API_Diagnostics",
# }

# # ============================================================
# # PAGE LOADER
# # ============================================================
# def import_and_run(module_path: str):
#     """Dynamically import and run a page module"""
#     try:
#         module = import_module(module_path)
#         if hasattr(module, "run"):
#             module.run(st)
#         else:
#             st.error(f"Module `{module_path}` has no run(st) function.")
#     except Exception as e:
#         st.exception(e)

# # ============================================================
# # MAIN APP
# # ============================================================
# def main():
#     ensure_session()

#     st.set_page_config(
#         page_title="Certify — ESG Rating Platform",
#         layout="wide",
#     )

#     st.title("Certify — Compliance & Certification Platform")

#     # --------------------------------------------------------
#     # Sidebar: User Info
#     # --------------------------------------------------------
#     st.sidebar.markdown("### Account")

#     if is_logged_in():
#         user = get_current_user()
#         st.sidebar.markdown(f"**User:** {user['email']}")
#         st.sidebar.markdown(f"**Roles:** {', '.join(user['roles'])}")

#         if st.sidebar.button("Logout"):
#             logout()
#             st.experimental_rerun()
#     else:
#         st.sidebar.markdown("**Not logged in**")

#     # --------------------------------------------------------
#     # Sidebar: Navigation (RBAC filtered)
#     # --------------------------------------------------------
#     st.sidebar.markdown("---")
#     st.sidebar.header("Navigation")

#     nav_items = []
#     current_user = get_current_user()

#     for page_name in PAGES.keys():
#         if page_name == "Login":
#             nav_items.append(page_name)
#         elif require_roles_for_page(page_name, current_user):
#             nav_items.append(page_name)

#     # Default selection
#     default_index = 0 if not is_logged_in() else min(1, len(nav_items) - 1)

#     choice = st.sidebar.radio(
#         "Go to",
#         nav_items,
#         index=default_index,
#     )

#     # --------------------------------------------------------
#     # Page Render
#     # --------------------------------------------------------
#     module_path = PAGES.get(choice)
#     if module_path:
#         import_and_run(module_path)
#     else:
#         st.error("Page not found.")

# # ============================================================
# # ENTRY POINT
# # ============================================================
# if __name__ == "__main__":
#     main()


# # streamlit_app/app.py
# """
# Hybrid router for Streamlit app (Option C).
# This file handles:
#  - session initialisation
#  - login check
#  - dynamic page router + sidebar navigation filtered by roles
# """

# import streamlit as st
# from importlib import import_module
# import os  # Add this import
# from pathlib import Path
# from streamlit_app.utils.auth_utils import (
#     ensure_session,
#     is_logged_in,
#     get_current_user,
#     require_roles_for_page,
# )
# from streamlit_app.utils.data_access import load_json

# # Map friendly names to module paths (pages have run(st) entrypoint)
# PAGES = {
#     "Login": "streamlit_app.pages.01_Login",
#     "Dashboard": "streamlit_app.pages.02_Dashboard",
#     "Assessment (Level 1)": "streamlit_app.pages.03_Company_Assessment_Level1",
#     "Assessment (Level 2)": "streamlit_app.pages.04_Company_Assessment_Level2",  # placeholder exists later
#     "Upload Document": "streamlit_app.pages.05_Document_Uploader",
#     "OCR Processor": "streamlit_app.pages.06_OCR_Processor",
#     "Media Checker": "streamlit_app.pages.07_Media_Checker",  # later batch
#     "Graph Explorer": "streamlit_app.pages.08_Graph_Explorer",  # later batch
#     "Reports (L1)": "streamlit_app.pages.09_Reports_Level1",  # later batch
#     "Reports (L2)": "streamlit_app.pages.10_Reports_Level2",  # later batch
#     "Aggregator Overview": "streamlit_app.pages.11_Aggregator_Company_Overview",
#     "Question Editor (Admin)": "streamlit_app.pages.12_Admin_Question_Editor",
#     "User Manager (Admin)": "streamlit_app.pages.13_Admin_User_Manager",
#     "Industry Clustering": "streamlit_app.pages.14_Industry_Clustering",
#     "API Diagnostics": "streamlit_app.pages.15_API_Diagnostics",
# }

# DATA_PATH = Path(os.getcwd()) / "backend" / "db" / "json_db"

# def import_and_run(module_path, st=st):
#     try:
#         mod = import_module(module_path)
#         if hasattr(mod, "run"):
#             mod.run(st)
#         else:
#             st.error(f"Module {module_path} missing run(st) function.")
#     except Exception as e:
#         st.exception(e)

# def main():
#     ensure_session()

#     st.set_page_config(page_title="Certify App", layout="wide")
#     st.title("Certify — Compliance & Certification Platform")

#     # show a small top bar with user info
#     if is_logged_in():
#         user = get_current_user()
#         st.sidebar.markdown(f"**Logged in as:** {user['email']}")
#         st.sidebar.markdown(f"**Roles:** {', '.join(user['roles'])}")
#     else:
#         st.sidebar.markdown("**Not logged in**")

#     # Build navigation items filtered by RBAC
#     nav_items = []
#     for name, module in PAGES.items():
#         # allow Login always
#         if name == "Login" or require_roles_for_page(name, get_current_user()):
#             nav_items.append(name)

#     # Sidebar navigation
#     st.sidebar.header("Navigation")
#     choice = st.sidebar.radio("Go to", nav_items, index=(0 if not is_logged_in() else 1))

#     # Quick logout
#     if is_logged_in():
#         if st.sidebar.button("Logout"):
#             from streamlit_app.utils.auth_utils import logout
#             logout()
#             st.experimental_rerun()

#     # Load the chosen page module and run it
#     module_path = PAGES.get(choice)
#     if module_path:
#         import_and_run(module_path)
#     else:
#         st.error("Page not found")

# if __name__ == "__main__":
#     main()
```

## 📁 `streamlit_app/pages/00_research_landscape.py`

```python
import json
import streamlit as st
import plotly.graph_objects as go

st.header("🔗 Research Framework Sankey Diagram")

# -------------------------------------------------
# Load research framework JSON
# -------------------------------------------------
with open("data/research_framework.json") as f:
    framework = json.load(f)

# -------------------------------------------------
# Helper functions (ROBUST)
# -------------------------------------------------
def get_label(item):
    if isinstance(item, dict):
        return (
            item.get("label")
            or item.get("title")
            or item.get("text")
            or item.get("id")
        )
    return str(item)


def get_description(item):
    if isinstance(item, dict):
        return (
            item.get("description")
            or item.get("question")
            or item.get("text")
            or ""
        )
    return ""

# -------------------------------------------------
# Normalize metrics (handles dict or list)
# -------------------------------------------------
metrics_items = []
metrics = framework.get("metrics", {})

if isinstance(metrics, dict):
    for _, metric_list in metrics.items():
        for m in metric_list:
            metrics_items.append({"id": m})
elif isinstance(metrics, list):
    metrics_items = metrics

# =================================================
# SECTION 1 — LIST FRAMEWORK DATA
# =================================================

with st.expander("📘 Research Questions", expanded=True):
    for rq in framework.get("research_questions", []):
        st.markdown(f"**{get_label(rq)}**  \n{get_description(rq)}")

with st.expander("🎯 Research Objectives"):
    for obj in framework.get("objectives", []):
        st.markdown(f"**{get_label(obj)}**  \n{get_description(obj)}")

with st.expander("🧪 Methodology"):
    for m in framework.get("methodology", []):
        st.markdown(f"**{get_label(m)}**  \n{get_description(m)}")

with st.expander("🧠 Hypotheses"):
    for h in framework.get("hypotheses", []):
        st.markdown(f"**{get_label(h)}**  \n{get_description(h)}")

with st.expander("📊 Evaluation Metrics"):
    for metric in metrics_items:
        st.markdown(f"**{get_label(metric)}**")

st.divider()

# =================================================
# SECTION 2 — SANKEY DIAGRAM
# =================================================

st.subheader("🔄 Research Logic Flow")

nodes = []
node_index = {}

def add_node(node_id, label):
    if node_id not in node_index:
        node_index[node_id] = len(nodes)
        nodes.append(label)

# Register nodes
for section in ["research_questions", "objectives", "methodology", "hypotheses"]:
    for item in framework.get(section, []):
        add_node(item["id"], get_label(item))

for metric in metrics_items:
    add_node(metric["id"], get_label(metric))

# Build links
sources, targets, values = [], [], []

for link in framework.get("connections", []):
    sources.append(node_index[link["source"]])
    targets.append(node_index[link["target"]])
    values.append(1)

# Create Sankey diagram
fig = go.Figure(
    go.Sankey(
        node=dict(
            pad=18,
            thickness=20,
            label=nodes
        ),
        link=dict(
            source=sources,
            target=targets,
            value=values
        )
    )
)

fig.update_layout(
    title="ESG Research Framework: Questions → Objectives → Methods → Hypotheses → Metrics",
    font_size=12
)

st.plotly_chart(fig, use_container_width=True)
```

## 📁 `streamlit_app/pages/00_thesis_landscape.py`

```python
import streamlit as st
from pathlib import Path

# -------------------------------------------------------
# Page Config
# -------------------------------------------------------
st.set_page_config(
    page_title="ESG Dashboard — Navigation & Documentation",
    layout="wide"
)

st.title("📊 ESG Sentence-Level Analytics Dashboard")
st.caption(
    "This dashboard provides an auditable, ontology-aware, sentence-level analysis "
    "of ESG disclosures across documents, models, and providers."
)

# -------------------------------------------------------
# Project Context
# -------------------------------------------------------
st.markdown("""
### 🎯 What this dashboard is for

This system is designed to:

- Parse **LLM-generated ESG annotations** from raw document text
- Normalize them using **auditable ESG ontologies**
- Compare **multiple models and providers**
- Inspect **sentiment, tone, aspect, and grounding**
- Support **research, assurance, and regulatory workflows**

All analysis is **sentence-level** and **traceable back to source text**.
""")

st.markdown("---")

# -------------------------------------------------------
# How to Navigate
# -------------------------------------------------------
st.markdown("""
## 🧭 How to navigate

Use the **left sidebar** to switch between pages.  
Each page focuses on a *specific stage* of the ESG analysis pipeline.

Below is a guided explanation of every page.
""")

# -------------------------------------------------------
# PAGE DOCUMENTATION
# -------------------------------------------------------

def page_doc(title, file, purpose, inputs, outputs, when_to_use):
    with st.expander(f"📄 {title}", expanded=False):
        st.markdown(f"""
**📁 File:** `{file}`

**🎯 Purpose**  
{purpose}

**📥 Inputs**  
{inputs}

**📤 Outputs / Visuals**  
{outputs}

**🧠 When to use this page**  
{when_to_use}
""")

# -------------------------------------------------------
# Core Pages
# -------------------------------------------------------

st.subheader("🧩 Core Analysis Pages")

page_doc(
    title="Parsed ESG Sentence Dashboard",
    file="app.py (this page)",
    purpose="""
Acts as the **entry point and documentation hub** for the entire ESG dashboard.
Provides context, navigation guidance, and analytical structure.
""",
    inputs="""
- No direct data processing
- Relies on downstream pages for computation
""",
    outputs="""
- Conceptual overview
- Page-by-page documentation
""",
    when_to_use="""
Start here if you are new to the dashboard or onboarding a new reviewer.
"""
)

page_doc(
    title="Distributions",
    file="Data Distribution.py / Data_New_Distribution.py",
    purpose="""
Explore **global distributions** of aspect categories, sentiment, and tone.
Useful for sanity checks and dataset-level patterns.
""",
    inputs="""
- `data_output.csv` or `output_in_csv.csv`
- Parsed ESG sentence records
""",
    outputs="""
- Bar charts
- Distribution tables
""",
    when_to_use="""
Use this first to understand dataset balance and annotation coverage.
"""
)

page_doc(
    title="Tone Distribution Explorer",
    file="Tone_Distribution.py",
    purpose="""
Compute **minimum-tone distributions** per (aspect × sentiment) group.
Designed for **balancing datasets** and detecting annotation bias.
""",
    inputs="""
- `output_in_csv.csv`
- Ontologies for aspect, sentiment, tone
""",
    outputs="""
- Minimum-tone tables
- Heatmaps
- Sankey flows
""",
    when_to_use="""
Use when preparing training / evaluation datasets or auditing tone bias.
"""
)

page_doc(
    title="Sankey: Aspect → Sentiment → Tone",
    file="Sankey.py / Data_New_Distribution.py",
    purpose="""
Visualize **information flow** from aspect → sentiment → tone using Sankey diagrams.
Ontology-aware and frequency-sorted.
""",
    inputs="""
- `output_in_csv.csv`
- Ontology-normalized fields
""",
    outputs="""
- Interactive Sankey diagrams
""",
    when_to_use="""
Use when explaining ESG narrative structure or reporting patterns.
"""
)

# -------------------------------------------------------
# Model & Grounding Analysis
# -------------------------------------------------------
st.subheader("🤖 Model & Grounding Analysis")

page_doc(
    title="Model Comparison",
    file="Model Comparison tab",
    purpose="""
Compare **sentence-level outputs across LLMs** on the same document and page.
Highlights agreement, disagreement, and missing coverage.
""",
    inputs="""
- Multiple model outputs per document
- Grounded ESG sentences
""",
    outputs="""
- Comparison tables
- Highlighted markdown
""",
    when_to_use="""
Use when evaluating model reliability or selecting a preferred model.
"""
)

page_doc(
    title="Grounding Audit",
    file="Grounding Audit tab",
    purpose="""
Verify that every ESG sentence is **actually present** in the source text.
Detects hallucinations or extraction errors.
""",
    inputs="""
- Parsed ESG sentences
- Original and cleaned markdown
""",
    outputs="""
- Grounding tables
- Missing sentence alerts
""",
    when_to_use="""
Use for assurance, compliance, or regulatory review.
"""
)

# -------------------------------------------------------
# Aspect & Topic Analysis
# -------------------------------------------------------
st.subheader("🧩 Aspect & Topic Analysis")

page_doc(
    title="Aspects (Raw)",
    file="01_Aspects_Raw.py",
    purpose="""
Inspect raw extracted ESG aspects before clustering or normalization.
""",
    inputs="""
- Parsed ESG sentences
""",
    outputs="""
- Aspect frequency tables
""",
    when_to_use="""
Use when refining aspect extraction or ontology mappings.
"""
)

page_doc(
    title="Aspect Clustering",
    file="02_Aspects_Clustered.py",
    purpose="""
Group fine-grained aspects into **manual, auditable clusters**.
""",
    inputs="""
- Raw aspects
- Manual cluster JSON
""",
    outputs="""
- Clustered aspect distributions
""",
    when_to_use="""
Use when moving from sentence-level detail to thematic analysis.
"""
)

page_doc(
    title="Top Aspect Clusters",
    file="Top Aspect Clusters tabs",
    purpose="""
Highlight the **dominant ESG themes** after clustering.
""",
    inputs="""
- Clustered aspect labels
""",
    outputs="""
- Ranked cluster charts
""",
    when_to_use="""
Use for executive summaries or research insights.
"""
)

# -------------------------------------------------------
# Footer
# -------------------------------------------------------
st.markdown("---")
st.markdown("""
### ✅ Design principles

- **Ontology-aware**: Every category is explainable
- **Auditable**: Every sentence is traceable
- **Model-agnostic**: Supports multiple LLMs
- **Research-grade**: Suitable for ESG, NLP, and compliance work
""")

st.caption("ESG Dashboard · Sentence-Level · Ontology-Driven · Auditable")
```

## 📁 `streamlit_app/pages/01_Login.py`

```python
import streamlit as st
from streamlit_app.utils.auth_utils import login, is_logged_in, get_current_user

def run(st=st):
    st.header("Sign in")

    if is_logged_in():
        user = get_current_user()
        st.success(f"Logged in as {user['email']}")
        return

    with st.form("login_form"):
        email = st.text_input("Email", value="admin@certify.com")
        password = st.text_input("Password", type="password", value="")
        submitted = st.form_submit_button("Sign in")

    if submitted:
        success = login(email, password)

        if success:
            st.success("Login successful")
            st.experimental_rerun()
        else:
            st.error("Invalid credentials")

            # 🔎 SHOW DEBUG INFO
            st.subheader("Debug info")
            st.json({
                "input_email": email,
                "input_password": password,
                "expected_password": st.session_state.get("_DEBUG_EXPECTED"),
                "password_match": st.session_state.get("_DEBUG_PASSWORD_OK"),
                "users_loaded": st.session_state.get("_DEBUG_USERS"),
                "reason": st.session_state.get("_DEBUG_REASON"),
            })


# # streamlit_app/pages/01_Login.py

# import streamlit as st
# from streamlit_app.utils.auth_utils import login, is_logged_in, get_current_user

# def run(st=st):
#     st.header("Sign in")

#     # If already logged in, show status
#     if is_logged_in():
#         user = get_current_user()
#         st.success(f"Logged in as {user['email']}")
#         st.info("Use the sidebar to navigate.")
#         return

#     # --- Login form ---
#     with st.form("login_form", clear_on_submit=False):
#         email = st.text_input("Email", value="")
#         password = st.text_input("Password", type="password", value="")
#         submitted = st.form_submit_button("Sign in")

#     # --- Handle submit ---
#     if submitted:
#         success = login(email.strip(), password)

#         if success:
#             st.success("Login successful")
#             st.experimental_rerun()
#         else:
#             st.error("Invalid credentials")


# # streamlit_app/pages/01_Login.py
# import streamlit as st
# from streamlit_app.utils.auth_utils import login, is_logged_in, get_current_user

# def run(st=st):
#     st.header("Sign in")

#     if is_logged_in():
#         user = get_current_user()
#         st.success(f"Already signed in as {user['email']}")
#         if st.button("Go to Dashboard"):
#             st.experimental_rerun()
#         return

#     with st.form("login_form"):
#         email = st.text_input("Email")
#         password = st.text_input("Password", type="password")
#         submitted = st.form_submit_button("Sign in")
#         if submitted:
#             ok = login(email.strip(), password)
#             if ok:
#                 st.success("Login successful")
#                 st.experimental_rerun()
#             else:
#                 st.error("Invalid credentials")
#     st.markdown("---")
#     st.info("Use your company account to sign in. Admin credentials are available in the seed DB.")
```

## 📁 `streamlit_app/pages/02_Dashboard.py`

```python
# streamlit_app/pages/02_Dashboard.py
import streamlit as st
import sys
import os

# Add the root directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
from streamlit_app.utils.auth_utils import get_current_user, is_logged_in
from streamlit_app.utils.data_access import load_json
from pathlib import Path

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"

def run(st=st):
    st.header("Dashboard")
    if not is_logged_in():
        st.warning("Please login to access the dashboard.")
        return

    user = get_current_user()
    st.subheader(f"Welcome, {user['email']}")
    st.markdown("#### Quick stats")

    # Show company-specific stats when a Company user
    if "Company" in user["roles"]:
        companies = load_json(DB_ROOT / "companies.json").get("companies", [])
        my_company = next((c for c in companies if c["id"] == user.get("company_id")), None)
        if my_company:
            st.metric("Company", my_company["name"])
            # load some aggregates
            assessments = load_json(DB_ROOT / "assessments_level1.json").get("assessments_level1", [])
            my_assess = [a for a in assessments if a["company_id"] == my_company["id"]]
            st.metric("Level1 assessments submitted", len(my_assess))
            st.markdown("**Certification status**")
            st.json(my_company.get("certification_status", {}))
        else:
            st.warning("No company found for your account.")

    # Admin view
    if "Admin" in user["roles"]:
        companies = load_json(DB_ROOT / "companies.json").get("companies", [])
        st.metric("Companies in DB", len(companies))
        users = load_json(DB_ROOT / "users.json").get("users", [])
        st.metric("Users", len(users))

    # Aggregator view
    if "Company_Aggregator" in user["roles"]:
        st.info("Aggregator: show grouped company status (placeholder)")

    st.markdown("---")
    st.markdown("Use the sidebar to navigate. Next steps: Submit Level 1 assessment, Upload evidence, Run OCR.")
```

## 📁 `streamlit_app/pages/03_Company_Assessment_Level1.py`

```python
import streamlit as st
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
from streamlit_app.utils.data_access import load_json, write_json
from streamlit_app.utils.paths import get_db_root

DB_ROOT = get_db_root()
ASSESS_PATH = DB_ROOT / "assessments_level1.json"

def run(st=st):
    st.header("Company Assessment — Level 1")

    if not is_logged_in():
        st.warning("Login required")
        return

    user = get_current_user()
    st.write("User:", user["email"])

    data = load_json(ASSESS_PATH)
    st.json(data)


# # streamlit_app/pages/03_Company_Assessment_Level1.py
# import streamlit as st
# from datetime import datetime
# from pathlib import Path
# from streamlit_app.utils.auth_utils import get_current_user, is_logged_in
# from streamlit_app.utils.data_access import load_json, write_json

# DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
# ASSESS_PATH = DB_ROOT / "assessments_level1.json"

# # Example question schema (in production, load from questions file)
# QUESTIONS = [
#     {"id": "Q01", "text": "Does your company have an ESG policy?", "type": "multiple_choice", "choices": ["Yes", "No"]},
#     {"id": "Q02", "text": "Provide your carbon reduction target (essay).", "type": "essay"}
# ]

# def run(st=st):
#     st.header("Company Assessment — Level 1")
#     if not is_logged_in():
#         st.warning("Please login first.")
#         return
#     user = get_current_user()
#     if "Company" not in user.get("roles", []):
#         st.error("Only Company users may submit Level 1 assessment.")
#         return

#     st.write("Please answer the following assessment questions:")
#     answers = {}
#     with st.form("l1_form"):
#         for q in QUESTIONS:
#             if q["type"] == "multiple_choice":
#                 answers[q["id"]] = st.radio(q["text"], q["choices"], key=q["id"])
#             elif q["type"] == "essay":
#                 answers[q["id"]] = st.text_area(q["text"], key=q["id"])
#         submitted = st.form_submit_button("Submit Level 1 Assessment")
#         if submitted:
#             # naive scoring: simple heuristics for demo
#             score = 0
#             if answers.get("Q01") == "Yes":
#                 score += 1.0
#             if answers.get("Q02") and len(answers.get("Q02")) > 10:
#                 score += 0.9
#             score = score / 2.0  # normalize 0..1

#             # load existing assessments
#             db = load_json(ASSESS_PATH)
#             entries = db.get("assessments_level1", [])
#             new = {
#                 "assessment_id": f"assess_{user['company_id']}_L1_{int(datetime.utcnow().timestamp())}",
#                 "company_id": user["company_id"],
#                 "level": 1,
#                 "submitted_at": datetime.utcnow().isoformat() + "Z",
#                 "answers": answers,
#                 "score": round(score, 3),
#                 "linked_documents": []
#             }
#             entries.append(new)
#             db["assessments_level1"] = entries
#             write_json(ASSESS_PATH, db)
#             st.success("Assessment submitted.")
#             st.json(new)
```

## 📁 `streamlit_app/pages/04_Company_Assessment_Level2.py`

```python
# streamlit_app/pages/04_Company_Assessment_Level2.py
import streamlit as st
from pathlib import Path
from datetime import datetime
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
from streamlit_app.utils.data_access import load_json, write_json

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
DOCS_PATH = DB_ROOT / "documents.json"
L2_PATH = DB_ROOT / "assessments_level2.json"
OCR_PATH = DB_ROOT / "ocr_results.json"

def run(st=st):
    st.header("Level 2 — Evidence Verification")
    if not is_logged_in():
        st.warning("Login required.")
        return
    user = get_current_user()
    if "Company" in user.get("roles", []):
        st.subheader("Upload evidence for a Level 1 assessment (Company)")
        l1_path = DB_ROOT / "assessments_level1.json"
        l1_db = load_json(l1_path).get("assessments_level1", [])
        my_l1 = [a for a in l1_db if a["company_id"] == user["company_id"]]
        if not my_l1:
            st.info("No Level 1 entries found. Complete Level 1 first.")
        else:
            sel = st.selectbox("Select Level 1 assessment", [a["assessment_id"] for a in my_l1])
            uploaded = st.file_uploader("Evidence file (pdf/jpg/png)", type=["pdf","png","jpg","jpeg"])
            if st.button("Upload evidence"):
                if not uploaded:
                    st.error("Choose file first")
                else:
                    company_dir = Path(os.getcwd()).parent / "storage" / "uploads" / user["company_id"]
                    company_dir.mkdir(parents=True, exist_ok=True)
                    fname = f"{int(datetime.utcnow().timestamp())}_{uploaded.name}"
                    dest = company_dir / fname
                    with open(dest, "wb") as f:
                        f.write(uploaded.getbuffer())
                    docs = load_json(DOCS_PATH).get("documents", [])
                    doc_id = f"doc_{user['company_id']}_{int(datetime.utcnow().timestamp())}"
                    obj = {
                        "doc_id": doc_id,
                        "company_id": user["company_id"],
                        "assessment_id": sel,
                        "filename": uploaded.name,
                        "file_path": str(dest),
                        "ocr_status": "pending",
                        "ocr_result_id": None,
                        "uploaded_at": datetime.utcnow().isoformat()+"Z"
                    }
                    docs.append(obj)
                    write_json(DOCS_PATH, {"documents": docs})
                    st.success("Evidence uploaded")
                    st.json(obj)

    if "Auditor" in user.get("roles", []) or "Admin" in user.get("roles", []):
        st.subheader("Auditor: review pending evidence")
        docs = load_json(DOCS_PATH).get("documents", [])
        pending = [d for d in docs if d.get("ocr_status") in (None, "pending", "processed")]
        if not pending:
            st.info("No pending docs")
            return
        sel = st.selectbox("Pending document", [f"{d['doc_id']} — {Path(d['file_path']).name}" for d in pending])
        doc_id = sel.split(" — ")[0]
        doc = next(d for d in pending if d["doc_id"]==doc_id)
        st.json(doc)
        # show OCR if exists
        ocr_db = load_json(OCR_PATH).get("ocr_results", [])
        ocr = next((o for o in ocr_db if o["doc_id"]==doc_id), None)
        if ocr:
            st.markdown("**OCR**")
            st.write(ocr.get("extracted_text",""))
            st.write("Confidence:", ocr.get("confidence_score"))
        decision = st.selectbox("Decision", ["approve","flag","require_more_evidence"])
        comments = st.text_area("Comments")
        if st.button("Apply decision"):
            l2_db = load_json(L2_PATH)
            entries = l2_db.get("level2_assessments", [])
            rec = {
                "assessment_id": f"assess_{doc['company_id']}_L2_{int(datetime.utcnow().timestamp())}",
                "company_id": doc["company_id"],
                "level": 2,
                "linked_level1": doc["assessment_id"],
                "evidence_documents": [doc["doc_id"]],
                "verification_steps": [
                    {"step":"auditor_review","status":decision,"auditor_id":user["id"],"comments":comments}
                ],
                "final_score": 0.0,
                "explainability": {"llm_summary":"","graph_paths":[]},
                "completed_at": datetime.utcnow().isoformat()+"Z"
            }
            entries.append(rec)
            l2_db["level2_assessments"] = entries
            write_json(L2_PATH, l2_db)
            st.success("Level 2 record created")
            st.json(rec)
```

## 📁 `streamlit_app/pages/05_Document_Uploader.py`

```python
# streamlit_app/pages/05_Document_Uploader.py
import streamlit as st
from pathlib import Path
from datetime import datetime
from streamlit_app.utils.auth_utils import get_current_user, is_logged_in
from streamlit_app.utils.data_access import load_json, write_json
import uuid
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
DOCS_PATH = DB_ROOT / "documents.json"
STORAGE_ROOT = Path(os.getcwd()).parent / "storage" / "uploads"

def run(st=st):
    st.header("Upload Evidence Document")
    if not is_logged_in():
        st.warning("Please login first.")
        return
    user = get_current_user()
    if "Company" not in user.get("roles", []):
        st.error("Only Company users can upload documents.")
        return

    st.markdown("Upload PDF or image as evidence for an assessment.")
    uploaded = st.file_uploader("Choose a file", type=["pdf", "png", "jpg", "jpeg"])
    assessment_id = st.text_input("Assessment ID (optional) — link to assessment", value="")
    if st.button("Upload"):
        if not uploaded:
            st.error("Choose a file first.")
            return
        # Save file
        company_dir = STORAGE_ROOT / user["company_id"]
        company_dir.mkdir(parents=True, exist_ok=True)
        filename = f"{uuid.uuid4().hex}_{uploaded.name}"
        dest = company_dir / filename
        with open(dest, "wb") as f:
            f.write(uploaded.getbuffer())

        # Update documents.json
        db = load_json(DOCS_PATH)
        entries = db.get("documents", [])
        doc_id = f"doc_{user['company_id']}_{int(datetime.utcnow().timestamp())}"
        doc_obj = {
            "doc_id": doc_id,
            "company_id": user["company_id"],
            "assessment_id": assessment_id or None,
            "filename": uploaded.name,
            "file_path": str(dest),
            "ocr_status": "pending",
            "ocr_result_id": None,
            "uploaded_at": datetime.utcnow().isoformat() + "Z"
        }
        entries.append(doc_obj)
        db["documents"] = entries
        write_json(DOCS_PATH, db)

        st.success("File uploaded.")
        st.json(doc_obj)
```

## 📁 `streamlit_app/pages/06_OCR_Processor.py`

```python
# streamlit_app/pages/06_OCR_Processor.py
import streamlit as st
from pathlib import Path
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
from streamlit_app.utils.data_access import load_json, write_json
from datetime import datetime
import pytesseract  # optional; placeholder, may not be installed
from PIL import Image
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
DOCS_PATH = DB_ROOT / "documents.json"
OCR_PATH = DB_ROOT / "ocr_results.json"

def simple_ocr_text(filepath: str) -> (str, float):
    """
    Placeholder OCR function.
    If pillow + pytesseract installed, run real OCR on images.
    For PDF, you will need pdf->image conversion (not included).
    Returns (text, confidence)
    """
    try:
        # Attempt to treat file as image
        img = Image.open(filepath)
        text = pytesseract.image_to_string(img)
        # crude confidence
        conf = 0.85 if len(text) > 20 else 0.45
        return text, conf
    except Exception:
        # fallback simulated extraction
        return "SIMULATED OCR TEXT: extracted content snippet...", 0.6

def run(st=st):
    st.header("OCR Processor")
    if not is_logged_in():
        st.warning("Please login to continue.")
        return
    user = get_current_user()
    if "Auditor" not in user.get("roles", []) and "Admin" not in user.get("roles", []):
        st.error("Only Auditor or Admin can run OCR processing.")
        return

    st.markdown("Select a pending document to process OCR for.")
    docs_db = load_json(DOCS_PATH).get("documents", [])
    pending = [d for d in docs_db if d.get("ocr_status") in (None, "pending")]
    if not pending:
        st.info("No pending documents.")
        return

    sel = st.selectbox("Pending documents", [f"{d['doc_id']} — {Path(d['file_path']).name}" for d in pending])
    if st.button("Run OCR"):
        # find doc
        doc_id = sel.split(" — ")[0]
        doc = next(d for d in pending if d["doc_id"] == doc_id)
        filepath = doc["file_path"]
        text, conf = simple_ocr_text(filepath)
        # write to OCR DB
        ocr_db = load_json(OCR_PATH)
        entries = ocr_db.get("ocr_results", [])
        ocr_id = f"ocr_{doc_id}_{int(datetime.utcnow().timestamp())}"
        ocr_obj = {
            "ocr_id": ocr_id,
            "doc_id": doc_id,
            "extracted_text": text,
            "named_entities": [],
            "confidence_score": round(conf, 3),
            "processed_at": datetime.utcnow().isoformat() + "Z"
        }
        entries.append(ocr_obj)
        ocr_db["ocr_results"] = entries
        write_json(OCR_PATH, ocr_db)
        # update document record
        for d in docs_db:
            if d["doc_id"] == doc_id:
                d["ocr_status"] = "processed"
                d["ocr_result_id"] = ocr_id
        write_json(DOCS_PATH, {"documents": docs_db})

        st.success("OCR completed.")
        st.json(ocr_obj)
```

## 📁 `streamlit_app/pages/07_Media_Checker.py`

```python
# streamlit_app/pages/07_Media_Checker.py
import streamlit as st
from pathlib import Path
from datetime import datetime
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
from streamlit_app.utils.data_access import load_json, write_json
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
MEDIA_PATH = DB_ROOT / "media_checks.json"

def simple_sentiment(text: str) -> float:
    pos = ["good","positive","award","reduce","improve","success","ambitious"]
    neg = ["violation","fined","investigation","scandal","emission","incident","accident","harm"]
    t = text.lower()
    score = sum(1 for w in pos if w in t) - sum(1 for w in neg if w in t)
    norm = score / max(len(t.split()),1)
    return round(max(min(norm,1.0), -1.0), 3)

def run(st=st):
    st.header("Media Checker")
    if not is_logged_in():
        st.warning("Login required")
        return
    user = get_current_user()
    st.subheader("Search media")
    company = st.text_input("Company ID (e.g., comp_001)")
    if st.button("Search"):
        db = load_json(MEDIA_PATH).get("media_checks", [])
        hits = [m for m in db if m["company_id"]==company]
        st.write(f"Found {len(hits)}")
        for h in hits:
            st.json(h)
    st.markdown("---")
    st.subheader("Add simulated media")
    with st.form("add_media"):
        comp = st.text_input("Company ID")
        platform = st.selectbox("Platform", ["news","twitter","linkedin","reddit"])
        url = st.text_input("Source URL")
        content = st.text_area("Content")
        submit = st.form_submit_button("Add media")
        if submit:
            if not comp or not content:
                st.error("company & content required")
            else:
                sent = simple_sentiment(content)
                db = load_json(MEDIA_PATH)
                entries = db.get("media_checks", [])
                media_id = f"media_{comp}_{int(datetime.utcnow().timestamp())}"
                obj = {
                    "media_id": media_id,
                    "company_id": comp,
                    "platform": platform,
                    "source_url": url or f"internal:{media_id}",
                    "content_text": content,
                    "sentiment": sent,
                    "stance": "positive" if sent>0.1 else ("negative" if sent<-0.1 else "neutral"),
                    "relevance_score": round(min(abs(sent)+0.5,1.0),3),
                    "verified_date": datetime.utcnow().isoformat()+"Z"
                }
                entries.append(obj)
                db["media_checks"] = entries
                write_json(MEDIA_PATH, db)
                st.success("Media added")
                st.json(obj)
```

## 📁 `streamlit_app/pages/08_Graph_Explorer.py`

```python
# streamlit_app/pages/08_Graph_Explorer.py
import streamlit as st
from pathlib import Path
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
from streamlit_app.utils.data_access import load_json, write_json
import networkx as nx
import matplotlib.pyplot as plt
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
GRAPH_PATH = DB_ROOT / "graph_store.json"

def run(st=st):
    st.header("Graph Explorer")
    if not is_logged_in():
        st.warning("Login required")
        return
    graph_db = load_json(GRAPH_PATH).get("graph", {"nodes": [], "edges": []})
    nodes = graph_db.get("nodes", [])
    edges = graph_db.get("edges", [])
    st.subheader("Nodes")
    for n in nodes:
        st.write(f"- {n['id']} ({n.get('type')}) {n.get('name','')}")
    st.subheader("Edges")
    for e in edges:
        st.write(f"- {e['source']} -[{e['relation']}]-> {e['target']}")

    st.markdown("---")
    with st.form("add_node"):
        nid = st.text_input("Node ID")
        ntype = st.selectbox("Type", ["Company","Document","Risk","Event","Entity"])
        name = st.text_input("Name")
        if st.form_submit_button("Add node"):
            nodes.append({"id": nid, "type": ntype, "name": name})
            write_json(GRAPH_PATH, {"graph": {"nodes": nodes, "edges": edges}})
            st.success("Node added")
    with st.form("add_edge"):
        src = st.text_input("Source ID", key="src")
        rel = st.text_input("Relation", key="rel")
        tgt = st.text_input("Target ID", key="tgt")
        if st.form_submit_button("Add edge"):
            edges.append({"source": src, "target": tgt, "relation": rel})
            write_json(GRAPH_PATH, {"graph": {"nodes": nodes, "edges": edges}})
            st.success("Edge added")

    if st.button("Render preview"):
        try:
            G = nx.DiGraph()
            for n in nodes:
                G.add_node(n["id"], label=n.get("name"))
            for e in edges:
                G.add_edge(e["source"], e["target"], relation=e.get("relation"))
            pos = nx.spring_layout(G, seed=42)
            plt.figure(figsize=(8,6))
            nx.draw(G, pos, with_labels=True, node_size=700, arrowsize=20)
            st.pyplot(plt)
        except Exception as ex:
            st.error(f"Could not render graph: {ex}")
```

## 📁 `streamlit_app/pages/09_Reports_Level1.py`

```python
# streamlit_app/pages/09_Reports_Level1.py
import streamlit as st
from pathlib import Path
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
from streamlit_app.utils.data_access import load_json
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
L1_PATH = DB_ROOT / "assessments_level1.json"
COMP_PATH = DB_ROOT / "companies.json"
TEMPLATE_PATH = DB_ROOT / "report_templates.json"

def run(st=st):
    st.header("Level 1 Reports")
    if not is_logged_in():
        st.warning("Login required")
        return
    companies = load_json(COMP_PATH).get("companies", [])
    sel = st.selectbox("Company", ["--select--"] + [c["id"] for c in companies])
    if sel and sel != "--select--":
        l1 = load_json(L1_PATH).get("assessments_level1", [])
        res = [a for a in l1 if a["company_id"]==sel]
        st.write(f"Found {len(res)} assessments")
        for r in res:
            st.json(r)
        # assemble report
        tmpl = load_json(TEMPLATE_PATH).get("report_templates", {}).get("level1", {})
        report = {"company_id": sel, "assessments": res, "sections": tmpl.get("sections", [])}
        if st.button("Download report JSON"):
            st.download_button("report", data=str(report), file_name=f"report_l1_{sel}.json")
        st.markdown("---")
        st.json(report)
```

## 📁 `streamlit_app/pages/10_Reports_Level2.py`

```python
# streamlit_app/pages/10_Reports_Level2.py
import streamlit as st
from pathlib import Path
from streamlit_app.utils.auth_utils import is_logged_in
from streamlit_app.utils.data_access import load_json
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
L2_PATH = DB_ROOT / "assessments_level2.json"
COMP_PATH = DB_ROOT / "companies.json"
CERT = DB_ROOT / "certification_rules.json"

def run(st=st):
    st.header("Level 2 Reports & Recommendation")
    if not is_logged_in():
        st.warning("Login required")
        return
    companies = load_json(COMP_PATH).get("companies", [])
    sel = st.selectbox("Company", ["--select--"] + [c["id"] for c in companies])
    if sel and sel != "--select--":
        l2 = load_json(L2_PATH).get("level2_assessments", [])
        entries = [e for e in l2 if e["company_id"]==sel]
        st.write(f"Found {len(entries)} L2 entries")
        for e in entries:
            st.json(e)
        # simple scoring
        if entries:
            avg = sum(e.get("final_score",0.0) for e in entries)/len(entries)
            st.write("Avg L2 score:", round(avg,3))
            rules = load_json(CERT).get("scoring_rules", {})
            threshold = rules.get("level2",{}).get("passing_threshold", 0.7)
            if avg >= threshold:
                st.success("Recommendation: Certified (subject to L1)")
            elif avg >= threshold - 0.1:
                st.warning("Recommendation: Conditional Certification")
            else:
                st.error("Recommendation: Not Certified")
        else:
            st.info("No L2 data.")
```

## 📁 `streamlit_app/pages/11_Aggregator_Company_Overview.py`

```python
# streamlit_app/pages/11_Aggregator_Company_Overview.py
import streamlit as st
from pathlib import Path
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
from streamlit_app.utils.data_access import load_json
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"

def run(st=st):
    st.header("Aggregator Overview")
    if not is_logged_in():
        st.warning("Login required")
        return
    user = get_current_user()
    if "Company_Aggregator" not in user.get("roles", []):
        st.error("Aggregator role required")
        return
    comps = load_json(DB_ROOT / "companies.json").get("companies", [])
    for c in comps:
        st.markdown(f"**{c['id']}** — {c['name']} ({c['industry']})")
        st.json(c.get("certification_status", {}))
```

## 📁 `streamlit_app/pages/12_Admin_Question_Editor.py`

```python
# streamlit_app/pages/12_Admin_Question_Editor.py
import streamlit as st
from pathlib import Path
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
from streamlit_app.utils.data_access import load_json, write_json
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
QUEST_PATH = DB_ROOT / "questions.json"

def run(st=st):
    st.header("Question Editor (Admin)")
    if not is_logged_in():
        st.warning("Login required")
        return
    user = get_current_user()
    if "Admin" not in user.get("roles", []):
        st.error("Admin required")
        return
    db = load_json(QUEST_PATH)
    questions = db.get("questions", [])
    st.subheader("Existing")
    for q in questions:
        st.write(f"- {q['id']}: {q.get('text')}")
    st.markdown("---")
    with st.form("add_q"):
        qid = st.text_input("Question ID")
        text = st.text_area("Text")
        qtype = st.selectbox("Type", ["multiple_choice","essay"])
        choices = st.text_input("Choices (comma separated)")
        if st.form_submit_button("Add"):
            new = {"id": qid, "text": text, "type": qtype}
            if qtype=="multiple_choice":
                new["choices"] = [c.strip() for c in choices.split(",") if c.strip()]
            questions.append(new)
            write_json(QUEST_PATH, {"questions": questions})
            st.success("Added")
            st.json(new)
```

## 📁 `streamlit_app/pages/13_Admin_User_Manager.py`

```python
# streamlit_app/pages/13_Admin_User_Manager.py
import streamlit as st
from pathlib import Path
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user, create_user
from streamlit_app.utils.data_access import load_json, write_json
from datetime import datetime
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
USERS_PATH = DB_ROOT / "users.json"

def run(st=st):
    st.header("User Manager")
    if not is_logged_in():
        st.warning("Login required")
        return
    user = get_current_user()
    if "Admin" not in user.get("roles", []):
        st.error("Admin required")
        return
    users = load_json(USERS_PATH).get("users", [])
    st.subheader("Existing users")
    for u in users:
        st.write(f"- {u['id']} — {u['email']} — {u.get('roles')}")
    st.markdown("---")
    with st.form("create_user"):
        uid = st.text_input("User ID")
        email = st.text_input("Email")
        pw = st.text_input("Password")
        roles = st.text_input("Roles (comma separated)")
        cid = st.text_input("Company ID (optional)")
        if st.form_submit_button("Create"):
            hashed = pw  # auth_utils will accept plain or bcrypt as available
            new = {"id": uid, "email": email, "password_hash": hashed, "roles":[r.strip() for r in roles.split(",") if r.strip()], "company_id": cid or None, "created_at": datetime.utcnow().isoformat()+"Z"}
            try:
                create_user(new)
                st.success("User created")
                st.json(new)
            except Exception as e:
                st.error(str(e))
```

## 📁 `streamlit_app/pages/14_Industry_Clustering.py`

```python
# streamlit_app/pages/14_Industry_Clustering.py
import streamlit as st
from pathlib import Path
from streamlit_app.utils.data_access import load_json, write_json
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
CLUSTERS_PATH = DB_ROOT / "clusters.json"
COMP_PATH = DB_ROOT / "companies.json"
L1_PATH = DB_ROOT / "assessments_level1.json"

def run(st=st):
    st.header("Industry Clustering (admin)")
    if not is_logged_in():
        st.warning("Login required")
        return
    user = get_current_user()
    if "Admin" not in user.get("roles", []):
        st.error("Admin required")
        return
    companies = load_json(COMP_PATH).get("companies", [])
    industry_map = {}
    for c in companies:
        industry_map.setdefault(c["industry"], []).append(c["id"])
    st.write(industry_map)
    if st.button("Run simple centroid clustering"):
        assessments = load_json(L1_PATH).get("assessments_level1", [])
        clusters = []
        for ind, comps in industry_map.items():
            scores = []
            for cid in comps:
                cs = [a.get("score",0) for a in assessments if a["company_id"]==cid]
                if cs:
                    scores.append(sum(cs)/len(cs))
            centroid = round(sum(scores)/len(scores),3) if scores else 0.0
            clusters.append({"industry":ind,"companies":comps,"centroid_score":centroid})
        write_json(CLUSTERS_PATH, {"industry_clusters": clusters})
        st.success("Clusters saved")
        st.json(clusters)
```

## 📁 `streamlit_app/pages/15_API_Diagnostics.py`

```python
# streamlit_app/pages/15_API_Diagnostics.py
import streamlit as st
from pathlib import Path
from streamlit_app.utils.auth_utils import is_logged_in, get_current_user
from streamlit_app.utils.data_access import load_json
import os

DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
FILES = ["users.json","companies.json","assessments_level1.json","assessments_level2.json","documents.json","ocr_results.json","media_checks.json","graph_store.json","clusters.json","roles_permissions.json","certification_rules.json"]

def run(st=st):
    st.header("API Diagnostics")
    if not is_logged_in():
        st.warning("Login required")
        return
    user = get_current_user()
    if "Admin" not in user.get("roles", []):
        st.error("Admin required")
        return
    for fname in FILES:
        path = DB_ROOT / fname
        exists = path.exists()
        size = path.stat().st_size if exists else 0
        st.write(f"- {fname}: exists={exists}, size={size}")
        if exists:
            data = load_json(path)
            if isinstance(data, dict):
                st.write("  keys:", list(data.keys()))
```

## 📁 `streamlit_app/pages/__init__.py`

```python

```

## 📁 `streamlit_app/utils/__init__.py`

```python

```

## 📁 `streamlit_app/utils/auth_utils.py`

```python
import streamlit as st
from typing import Optional
from datetime import datetime

from streamlit_app.utils.data_access import load_json, write_json
from streamlit_app.utils.paths import get_db_root

DB_ROOT = get_db_root()
USERS_PATH = DB_ROOT / "users.json"

# ============================================================
# SESSION
# ============================================================
def ensure_session():
    if "auth" not in st.session_state:
        st.session_state.auth = {"logged_in": False, "user_id": None}

# ============================================================
# USERS
# ============================================================
def get_users():
    return load_json(USERS_PATH).get("users", [])

def find_user_by_email(email: str) -> Optional[dict]:
    for u in get_users():
        if u["email"].lower() == email.lower():
            return u
    return None

def verify_password(plain: str, stored: str) -> bool:
    return plain.strip() == stored.strip()

def login(email: str, password: str) -> bool:
    ensure_session()
    user = find_user_by_email(email)
    if not user:
        return False
    if verify_password(password, user.get("password_hash", "")):
        st.session_state.auth = {"logged_in": True, "user_id": user["id"]}
        return True
    return False

def logout():
    st.session_state.auth = {"logged_in": False, "user_id": None}

def is_logged_in() -> bool:
    ensure_session()
    return st.session_state.auth["logged_in"]

def get_current_user() -> Optional[dict]:
    uid = st.session_state.auth.get("user_id")
    if not uid:
        return None
    for u in get_users():
        if u["id"] == uid:
            return u
    return None

# ============================================================
# RBAC
# ============================================================
PAGE_ROLE_MAP = {
    "Dashboard": ["Admin", "Company", "Company_Aggregator", "Auditor"],
    "Assessment (Level 1)": ["Company"],
    "Assessment (Level 2)": ["Company", "Auditor"],
    "Upload Document": ["Company"],
    "OCR Processor": ["Admin", "Auditor"],
    "Aggregator Overview": ["Company_Aggregator"],
    "Question Editor (Admin)": ["Admin"],
    "User Manager (Admin)": ["Admin"],
    "Industry Clustering": ["Admin"],
    "API Diagnostics": ["Admin"],
}

def require_roles_for_page(page_name: str, user: Optional[dict]) -> bool:
    if page_name == "Login":
        return True
    required = PAGE_ROLE_MAP.get(page_name)
    if not required:
        return True
    if not user:
        return False
    return any(r in user.get("roles", []) for r in required)

# ============================================================
# ADMIN CREATE USER
# ============================================================
def create_user(user_obj: dict) -> dict:
    db = load_json(USERS_PATH)
    users = db.get("users", [])
    if find_user_by_email(user_obj["email"]):
        raise ValueError("Email already exists")
    users.append(user_obj)
    db["users"] = users
    write_json(USERS_PATH, db)
    return user_obj


# # streamlit_app/utils/auth_utils.py

# import os
# import streamlit as st
# from pathlib import Path
# from typing import Optional

# from streamlit_app.utils.data_access import load_json, write_json

# # ============================================================
# # AUTH CONFIG (DEV MODE)
# # ============================================================
# # IMPORTANT:
# # We explicitly disable bcrypt because users.json contains
# # placeholder hashes like "HASH_ADMIN".
# # This avoids bcrypt.checkpw() failures.

# _HAS_BCRYPT = False   # ← THIS IS THE KEY FIX

# # ============================================================
# # PATHS
# # ============================================================
# DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
# USERS_PATH = DB_ROOT / "users.json"

# # ============================================================
# # SESSION
# # ============================================================
# def ensure_session():
#     if "auth" not in st.session_state:
#         st.session_state.auth = {
#             "logged_in": False,
#             "user_id": None,
#         }

# # ============================================================
# # USERS
# # ============================================================
# def get_users():
#     data = load_json(USERS_PATH)
#     return data.get("users", [])

# def find_user_by_email(email: str) -> Optional[dict]:
#     for u in get_users():
#         if u["email"].lower() == email.lower():
#             return u
#     return None

# # ============================================================
# # PASSWORD HANDLING (DEV)
# # ============================================================
# def verify_password(plain: str, stored: str) -> bool:
#     """
#     DEV MODE:
#     - stored value is treated as plain text
#     - e.g. HASH_ADMIN == HASH_ADMIN
#     """
#     return plain == stored

# # ============================================================
# # LOGIN / LOGOUT
# # ============================================================
# def login(email: str, password: str) -> bool:
#     ensure_session()
#     user = find_user_by_email(email)

#     if not user:
#         return False

#     if verify_password(password, user.get("password_hash", "")):
#         st.session_state.auth = {
#             "logged_in": True,
#             "user_id": user["id"],
#         }
#         return True

#     return False

# def logout():
#     st.session_state.auth = {
#         "logged_in": False,
#         "user_id": None,
#     }

# def is_logged_in() -> bool:
#     ensure_session()
#     return st.session_state.auth.get("logged_in", False)

# def get_current_user() -> Optional[dict]:
#     ensure_session()
#     uid = st.session_state.auth.get("user_id")
#     if not uid:
#         return None

#     for u in get_users():
#         if u["id"] == uid:
#             return u
#     return None

# # ============================================================
# # RBAC
# # ============================================================
# PAGE_ROLE_MAP = {
#     "Dashboard": ["Admin", "Company", "Company_Aggregator", "Auditor"],
#     "Assessment (Level 1)": ["Company"],
#     "Assessment (Level 2)": ["Company", "Auditor"],
#     "Upload Document": ["Company"],
#     "OCR Processor": ["Auditor", "Admin"],
#     "Aggregator Overview": ["Company_Aggregator"],
#     "Question Editor (Admin)": ["Admin"],
#     "User Manager (Admin)": ["Admin"],
#     "Industry Clustering": ["Admin"],
#     "API Diagnostics": ["Admin"],
# }

# def require_roles_for_page(page_name: str, user: Optional[dict]) -> bool:
#     if page_name == "Login":
#         return True

#     required = PAGE_ROLE_MAP.get(page_name)
#     if not required:
#         return True

#     if not user:
#         return False

#     return any(r in user.get("roles", []) for r in required)

# # ============================================================
# # ADMIN HELPER
# # ============================================================
# def create_user(user_obj: dict) -> dict:
#     """
#     user_obj example:
#     {
#         "id": "...",
#         "email": "...",
#         "password_hash": "...",
#         "roles": [...],
#         "company_id": "...",
#         "created_at": "..."
#     }
#     """
#     db = load_json(USERS_PATH)
#     users = db.get("users", [])

#     if find_user_by_email(user_obj["email"]):
#         raise ValueError("Email already exists")

#     users.append(user_obj)
#     db["users"] = users
#     write_json(USERS_PATH, db)
#     return user_obj


# # streamlit_app/utils/auth_utils.py
# import os
# import streamlit as st
# from pathlib import Path
# from typing import Optional
# from streamlit_app.utils.data_access import load_json, write_json

# # bcrypt optional
# # try:
# #     import bcrypt
# #     _HAS_BCRYPT = True
# # except Exception:
# #     _HAS_BCRYPT = False
# _HAS_BCRYPT = False


# DB_ROOT = Path(os.getcwd()) / "backend" / "db" / "json_db"
# USERS_PATH = DB_ROOT / "users.json"

# def ensure_session():
#     if "auth" not in st.session_state:
#         st.session_state.auth = {"logged_in": False, "user_id": None}

# def get_users():
#     data = load_json(USERS_PATH)
#     return data.get("users", [])

# def find_user_by_email(email: str) -> Optional[dict]:
#     for u in get_users():
#         if u["email"].lower() == email.lower():
#             return u
#     return None

# def hash_password(plain: str) -> str:
#     if _HAS_BCRYPT:
#         return bcrypt.hashpw(plain.encode(), bcrypt.gensalt()).decode()
#     return plain  # fallback (not secure)

# def verify_password(plain: str, hashed: str) -> bool:
#     if _HAS_BCRYPT:
#         try:
#             return bcrypt.checkpw(plain.encode(), hashed.encode())
#         except Exception:
#             return False
#     return plain == hashed

# def login(email: str, password: str) -> bool:
#     ensure_session()
#     user = find_user_by_email(email)
#     if not user:
#         return False
#     if verify_password(password, user.get("password_hash","")):
#         st.session_state.auth = {"logged_in": True, "user_id": user["id"]}
#         return True
#     return False

# def logout():
#     st.session_state.auth = {"logged_in": False, "user_id": None}

# def is_logged_in() -> bool:
#     ensure_session()
#     return st.session_state.auth.get("logged_in", False)

# def get_current_user() -> Optional[dict]:
#     ensure_session()
#     uid = st.session_state.auth.get("user_id")
#     if not uid:
#         return None
#     for u in get_users():
#         if u["id"] == uid:
#             return u
#     return None

# # RBAC mapping used by app.py
# PAGE_ROLE_MAP = {
#     "Dashboard": ["Admin", "Company", "Company_Aggregator", "Auditor"],
#     "Assessment (Level 1)": ["Company"],
#     "Assessment (Level 2)": ["Company", "Auditor"],
#     "Upload Document": ["Company"],
#     "OCR Processor": ["Auditor", "Admin"],
#     "Aggregator Overview": ["Company_Aggregator"],
#     "Question Editor (Admin)": ["Admin"],
#     "User Manager (Admin)": ["Admin"],
#     "Industry Clustering": ["Admin"],
#     "API Diagnostics": ["Admin"]
# }

# def require_roles_for_page(page_name: str, user: Optional[dict]) -> bool:
#     if page_name == "Login":
#         return True
#     required = PAGE_ROLE_MAP.get(page_name)
#     if not required:
#         return True
#     if not user:
#         return False
#     user_roles = user.get("roles", [])
#     return any(r in user_roles for r in required)

# # helper for admin user creation (used by admin page)
# def create_user(user_obj: dict) -> dict:
#     # user_obj: {id,email,password_hash,roles,company_id,created_at}
#     db = load_json(USERS_PATH)
#     users = db.get("users", [])
#     if find_user_by_email(user_obj["email"]):
#         raise ValueError("Email already exists")
#     users.append(user_obj)
#     db["users"] = users
#     write_json(USERS_PATH, db)
#     return user_obj
```

## 📁 `streamlit_app/utils/data_access.py`

```python
# streamlit_app/utils/data_access.py
import json
from pathlib import Path
from typing import Any, Dict

def load_json(path: Path) -> Dict[str, Any]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}
    except Exception as e:
        raise

def write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
```

## 📁 `streamlit_app/utils/paths.py`

```python
# streamlit_app/utils/paths.py
from pathlib import Path

def get_project_root() -> Path:
    """
    Returns project root:
    esg-birru/
    """
    return Path(__file__).resolve().parents[2]

def get_db_root() -> Path:
    """
    Returns backend/db/json_db
    """
    return get_project_root() / "backend" / "db" / "json_db"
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

## 📁 `thesis_research_question.md`

```markdown
https://chatgpt.com/c/6953fb69-c6a4-8326-8979-5ae5ae021d5f

Absolutely — your dashboard is already **research-grade** in structure. Below is a **fully aligned research framework** that you can directly reuse for:

* 📄 **Academic paper / thesis chapter**
* 🧪 **Methodology section**
* 🧾 **Assurance / audit documentation**
* 📊 **Model evaluation protocol**

I’ve tailored this **specifically to your sentence-level, ontology-aware ESG system**, not a generic ESG NLP study.

---

# 📘 Research Framework for the ESG Sentence-Level Analytics Dashboard

---

## 1️⃣ Research Problem Statement

Despite the rapid adoption of Large Language Models (LLMs) for ESG analysis, **most ESG NLP systems lack**:

* Sentence-level traceability
* Ontology-grounded interpretations
* Auditable comparisons across models
* Explicit grounding to source documents

This creates **risks of hallucination, bias, and non-reproducibility**, particularly in regulatory, assurance, and academic contexts.

---

## 2️⃣ Research Objectives

### 🎯 Primary Objective

To design and evaluate an **auditable, ontology-aware, sentence-level ESG analytics framework** that enables transparent comparison of ESG disclosures across documents and LLMs.

### 🎯 Secondary Objectives

1. To assess **how different LLMs vary** in ESG sentence extraction, sentiment, tone, and aspect labeling.
2. To detect **systematic biases** in tone and sentiment distributions across ESG categories.
3. To ensure **grounding fidelity**, verifying that extracted ESG claims exist in source text.
4. To enable **manual and explainable aspect clustering** suitable for regulatory and research use.

---

## 3️⃣ Research Questions (RQs)

### 🧩 Core Research Questions

**RQ1.**
How consistent are LLMs in extracting ESG-relevant sentences from the same disclosure documents? https://scholar.google.com/scholar_labs/search/session/4242399186654639354?hl=en

**RQ2.**
How do sentiment and tone distributions differ across ESG aspects (E, S, G) at the sentence level? https://scholar.google.com/scholar_labs/search/session/10195076871992993645?hl=en

**RQ3.**
Do LLMs exhibit systematic tone bias (e.g., overuse of “Commitment” vs “Outcome”) across ESG categories? https://scholar.google.com/scholar_labs/search/session/16852634686792540687?hl=en

**RQ4.**
To what extent are extracted ESG sentences **grounded in the original source text**?  https://scholar.google.com/scholar_labs/search/session/10787139773251609245?hl=en

**RQ5.**
Can manual, ontology-driven aspect clustering improve interpretability without sacrificing traceability? https://scholar.google.com/scholar_labs/search/session/14570758740796368483?hl=en

---

## 4️⃣ Methodology

### 🔬 Overall Design

This study follows a **modular, pipeline-based NLP methodology** with explicit audit points.

```
Raw ESG Documents
      ↓
LLM Sentence Extraction
      ↓
Ontology Normalization
      ↓
Sentence-Level Analysis
      ↓
Model Comparison & Grounding Audit
```

---

### 4.1 Data Collection

**Inputs**

* ESG reports, sustainability disclosures, annual reports
* Multiple LLM outputs per document (e.g., GPT-based, domain-specific models)

**Unit of Analysis**

* **Individual sentences** (not paragraphs or documents)

---

### 4.2 ESG Ontology Normalization

Each sentence is normalized into:

| Dimension       | Description                                     |
| --------------- | ----------------------------------------------- |
| Aspect Category | E, S, G or combinations (E-G, S-G, etc.)        |
| Sentiment       | Positive, Neutral, Negative                     |
| Tone            | Commitment, Outcome, Policy, Risk, Aspirational |
| Grounding       | Presence in source text                         |

Ontology rules are:

* Manually defined
* Human-auditable
* Consistent across models

---

### 4.3 Aspect Clustering (Manual, Auditable)

Instead of black-box topic modeling:

* Raw aspects → **manual JSON clusters**
* One-to-many mapping supported
* No embeddings or latent representations

This ensures:

* Explainability
* Reproducibility
* Regulatory defensibility

---

### 4.4 Model Comparison

For identical documents:

* Compare sentence coverage
* Compare aspect, sentiment, tone assignments
* Identify missing, extra, or conflicting sentences

This enables **model reliability assessment** rather than raw accuracy claims.

---

### 4.5 Grounding Audit

Each ESG sentence is verified against:

* Original document text
* Cleaned markdown version

Flags:

* ❌ Hallucinated sentences
* ⚠️ Partial matches
* ✅ Fully grounded sentences

---

## 5️⃣ Evaluation Metrics

### 📊 5.1 Coverage Metrics

| Metric            | Description                                     |
| ----------------- | ----------------------------------------------- |
| Sentence Coverage | % of ESG-relevant sentences extracted           |
| Aspect Coverage   | Distribution across E/S/G                       |
| Missing Coverage  | Sentences extracted by one model but not others |

---

### 📊 5.2 Distribution Metrics

| Metric              | Description                          |
| ------------------- | ------------------------------------ |
| Aspect Distribution | Frequency per ESG category           |
| Sentiment Balance   | Positive / Neutral / Negative ratios |
| Tone Balance        | Commitment vs Outcome vs Policy      |

Used for:

* Dataset sanity checks
* Bias detection

---

### 📊 5.3 Minimum-Tone Metrics (Your Key Innovation)

| Metric                                | Purpose                        |
| ------------------------------------- | ------------------------------ |
| Minimum Tone per (Aspect × Sentiment) | Detect annotation sparsity     |
| Tone Entropy                          | Measure diversity vs dominance |
| Imbalance Score                       | Identify overrepresented tones |

---

### 📊 5.4 Grounding Metrics

| Metric             | Description                    |
| ------------------ | ------------------------------ |
| Grounded Rate      | % of sentences found in source |
| Hallucination Rate | % missing from source          |
| Partial Match Rate | Approximate grounding          |

---

### 📊 5.5 Inter-Model Agreement (Optional)

| Metric           | Description                  |
| ---------------- | ---------------------------- |
| Sentence Overlap | Jaccard similarity           |
| Label Agreement  | Aspect / sentiment agreement |
| Tone Divergence  | Tone assignment variance     |

---

## 6️⃣ Expected Contributions

### 📌 Technical Contributions

* Sentence-level ESG analytics framework
* Ontology-first ESG NLP design
* Grounding-aware LLM auditing pipeline

### 📌 Practical Contributions

* ESG assurance tooling
* Regulatory-ready transparency
* Model benchmarking beyond accuracy

### 📌 Research Contributions

* Reproducible ESG NLP methodology
* Bias-aware tone analysis
* Explainable aspect clustering

---

## 7️⃣ Threats to Validity

| Threat                | Mitigation                |
| --------------------- | ------------------------- |
| LLM variability       | Multi-model comparison    |
| Ontology subjectivity | Explicit JSON definitions |
| Dataset bias          | Distribution diagnostics  |
| Hallucination         | Grounding audit           |

---

## 8️⃣ How This Maps to Your Dashboard Pages

| Dashboard Page    | Research Role                |
| ----------------- | ---------------------------- |
| Distributions     | Dataset diagnostics          |
| Tone Explorer     | Bias & balance analysis      |
| Sankey            | Narrative structure analysis |
| Model Comparison  | RQ1, RQ5                     |
| Grounding Audit   | RQ4                          |
| Aspect Clustering | Interpretability study       |

---

## 9️⃣ Optional: Paper / Thesis Titles

* *“Auditable Sentence-Level ESG Analysis Using Ontology-Grounded Large Language Models”*
* *“Beyond ESG Scores: A Grounded, Sentence-Level Framework for ESG Disclosure Analysis”*
* *“Evaluating ESG Narratives in LLMs: A Transparency-First Approach”*

---

If you want next, I can:

* ✍️ Turn this into a **formal academic paper outline**
* 📄 Generate a **Methods section in LaTeX**
* 📊 Map **each metric to dashboard code**
* 🧾 Create a **regulatory assurance checklist**

Just tell me how far you want to take this.
```

## 📁 `tools/data.py`

```python
import sys
from pathlib import Path

# ==================================================
# CONFIG
# ==================================================
ROOT = Path(__file__).resolve().parents[1]
CODEBASE_ROOT = ROOT / "codebase"
DOCS_ROOT = ROOT / "docs"

EXCLUDE_DIRS = {
    "__pycache__",
    ".git",
    ".venv",
    "venv",
    ".idea",
    ".vscode",
    "node_modules",
    "extracted",
    "docs",
}

EXCLUDE_FILES = {
    ".DS_Store",
}

TEXT_EXTENSIONS = {
    ".py",
    ".md",
    ".json",
    ".yaml",
    ".yml",
    ".txt",
    ".csv",
    ".toml",
    ".ini",
    ".env",
}

# ==================================================
# HELPERS
# ==================================================
def is_text_file(path: Path) -> bool:
    return path.suffix.lower() in TEXT_EXTENSIONS


def should_skip(path: Path) -> bool:
    if path.name in EXCLUDE_FILES:
        return True
    for part in path.parts:
        if part in EXCLUDE_DIRS:
            return True
    return False


def fence_for_extension(ext: str) -> str:
    return {
        ".py": "python",
        ".json": "json",
        ".md": "markdown",
        ".yaml": "yaml",
        ".yml": "yaml",
        ".csv": "csv",
        ".toml": "toml",
        ".ini": "ini",
        ".txt": "",
    }.get(ext.lower(), "")


# ==================================================
# MAIN LOGIC
# ==================================================
def dump_codebase(codebase_name: str):
    codebase_path = CODEBASE_ROOT / codebase_name

    if not codebase_path.exists():
        raise FileNotFoundError(f"❌ Codebase not found: {codebase_path}")

    out_dir = DOCS_ROOT / codebase_name
    out_dir.mkdir(parents=True, exist_ok=True)

    out_file = out_dir / "code_dump.md"

    lines = []
    lines.append(f"# 📦 Full Code Dump — `{codebase_name}`\n")
    lines.append("> Auto-generated snapshot of the entire codebase\n")
    lines.append("---\n")

    for path in sorted(codebase_path.rglob("*")):
        if path.is_dir():
            continue
        if should_skip(path):
            continue
        if not is_text_file(path):
            continue

        rel_path = path.relative_to(codebase_path)
        ext = path.suffix.lower()
        fence = fence_for_extension(ext)

        lines.append(f"## 📁 `{rel_path}`\n")

        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            content = path.read_text(errors="ignore")

        lines.append(f"```{fence}")
        lines.append(content.rstrip())
        lines.append("```")
        lines.append("")

    out_file.write_text("\n".join(lines), encoding="utf-8")

    print(f"✅ Full codebase dumped to {out_file}")


# ==================================================
# CLI
# ==================================================
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python tools/dump_codebase_to_markdown.py <codebase_name>")
        sys.exit(1)

    dump_codebase(sys.argv[1])
```
