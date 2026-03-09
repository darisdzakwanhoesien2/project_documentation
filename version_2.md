docs/esg_project/esg-birru/level_1.json (and level_6.json)
{
 "tier_1": {
  "project_id": "esg-birru",
  "system_type": "streamlit_app",
  "primary_purpose": "To design and evaluate an explainable, evidence-aware ESG scoring system for SMEs that balances practical deployability with scientific rigor using self-assessment, document verification, and external media intelligence.",
  "intended_users": [
   "Admin",
   "Company",
   "Company_Aggregator",
   "Auditor / Certifier"
  ],
  "entry_points": {
   "ui": [
    "streamlit_app/app.py"
   ],
   "cli": [],
   "api": [
    "backend/api/auth_api.py",
    "backend/api/ocr_api.py",
    "backend/api/media_api.py",
    "backend/api/graph_api.py",
    "backend/api/report_api.py"
   ]
  },
  "core_capabilities": [
   "Two-tier ESG certification pipeline (Level 1 self-assessment and Level 2 evidence-validation)",
   "OCR-based information extraction from documentary evidence",
   "External media and social signal monitoring for contradiction detection",
   "Knowledge graph-based claim-to-evidence traceability and reasoning",
   "Explainable AI (XAI) narratives for scores using LLMs",
   "Industry-specific clustering and benchmarking"
  ],
  "out_of_scope": [
   "Full corporate ESG disclosures beyond SME constraints",
   "Completely automated auditing without human-in-the-loop validation",
   "Real-time financial trading or credit scoring without risk proxies"
  ],
  "deployment_context": "Research-based production system.",
  "dependencies": {
   "internal": [
    "ai_modules",
    "backend services",
    "streamlit_app components",
    "json_db storage layer"
   ],
   "external": [
    "Streamlit",
    "PaddleOCR",
    "Tesseract",
    "Neo4j (future migration target)",
    "Twitter/X API",
    "Facebook API",
    "LinkedIn API",
    "Reddit API",
    "Local News APIs",
    "LLM services"
   ]
  }
 },
 "tier_6": {
  "documentation_coverage": {
   "ui": "complete",
   "logic": "partial",
   "data": "complete",
   "architecture": "partial"
  },
  "known_assumptions": [
   "SME self-reported data is the foundational truth for Level 1 certification",
   "Documentary evidence significantly improves score reliability compared to self-declaration",
   "External APIs provide accessible and relevant signals for contradiction detection",
   "File-based JSON storage is sufficient for the initial research and evaluation phase"
  ],
  "identified_risks": [
   {
    "risk": "Greenwashing and self-reporting bias in unverified Level 1 assessments",
    "severity": "high",
    "affected_area": "Assessment Scoring"
   },
   {
    "risk": "Sentiment or stance analysis errors leading to false contradiction flags",
    "severity": "medium",
    "affected_area": "Media Intelligence Module"
   },
   {
    "risk": "Scalability and data integrity limitations of file-based JSON persistence",
    "severity": "medium",
    "affected_area": "Backend Data Access"
   }
  ],
  "data_quality_notes": [
   "Conservative weighting applied to unverified self-assessment scores",
   "Missing-data penalties for incomplete questionnaires",
   "OCR accuracy and evidence coverage ratios used as verification metrics"
  ],
  "limitations": [
   "Graph reasoning is currently limited to pre-Neo4j JSON traversals",
   "Industry benchmarking is restricted to sectors defined in industry_map.json",
   "Longitudinal analysis is constrained by simulated risk timeseries"
  ],
  "technical_debt": [
   "Pending migration from JSON-based storage to SQL and Neo4j production environments",
   "Incomplete implementation of advanced stance detection and neuro-symbolic logic",
   "Redundant path management utilities (fix_paths.py and paths.py)"
  ],
  "audit_readiness": "medium"
 }
}

docs/esg_project/esg-birru/level_2.json
{
  "pages": [
    {
      "file": "00_research_landscape.py",
      "title": "Research Landscape",
      "intent": "overview",
      "primary_actions": ["view_framework"],
      "inputs": ["unknown"],
      "outputs": ["research_context"]
    },
    {
      "file": "00_thesis_landscape.py",
      "title": "Thesis Landscape",
      "intent": "overview",
      "primary_actions": ["view_methodology"],
      "inputs": ["unknown"],
      "outputs": ["thesis_mapping"]
    },
    {
      "file": "01_Login.py",
      "title": "Login",
      "intent": "utility",
      "primary_actions": ["authenticate_user"],
      "inputs": ["username", "password"],
      "outputs": ["user_session", "role_permissions"]
    },
    {
      "file": "02_Dashboard.py",
      "title": "Dashboard",
      "intent": "overview",
      "primary_actions": ["view_status_summary"],
      "inputs": ["user_session"],
      "outputs": ["kpi_metrics", "assessment_status"]
    },
    {
      "file": "03_Company_Assessment_Level1.py",
      "title": "Company Assessment Level 1",
      "intent": "workflow",
      "primary_actions": ["submit_self_assessment"],
      "inputs": ["question_responses"],
      "outputs": ["basic_esg_score", "explainability_data"]
    },
    {
      "file": "04_Company_Assessment_Level2.py",
      "title": "Company Assessment Level 2",
      "intent": "workflow",
      "primary_actions": ["verify_evidence"],
      "inputs": ["ocr_results", "media_signals"],
      "outputs": ["validated_esg_score", "confidence_labels"]
    },
    {
      "file": "05_Document_Uploader.py",
      "title": "Document Uploader",
      "intent": "workflow",
      "primary_actions": ["upload_evidence"],
      "inputs": ["raw_documents"],
      "outputs": ["storage_reference"]
    },
    {
      "file": "06_OCR_Processor.py",
      "title": "OCR Processor",
      "intent": "analysis",
      "primary_actions": ["extract_text"],
      "inputs": ["uploaded_files"],
      "outputs": ["ocr_json_results"]
    },
    {
      "file": "07_Media_Checker.py",
      "title": "Media Checker",
      "intent": "analysis",
      "primary_actions": ["scrape_social_media", "check_news"],
      "inputs": ["company_name", "apis"],
      "outputs": ["sentiment_analysis", "risk_flags"]
    },
    {
      "file": "08_Graph_Explorer.py",
      "title": "Graph Explorer",
      "intent": "visualization",
      "primary_actions": ["traverse_relationships"],
      "inputs": ["entity_id"],
      "outputs": ["knowledge_graph_view"]
    },
    {
      "file": "09_Reports_Level1.py",
      "title": "Reports Level 1",
      "intent": "analysis",
      "primary_actions": ["generate_summary_report"],
      "inputs": ["assessment_id"],
      "outputs": ["pdf_report", "llm_narrative"]
    },
    {
      "file": "10_Reports_Level2.py",
      "title": "Reports Level 2",
      "intent": "analysis",
      "primary_actions": ["generate_final_certification"],
      "inputs": ["assessment_id", "verification_logs"],
      "outputs": ["final_certification_report"]
    },
    {
      "file": "11_Aggregator_Company_Overview.py",
      "title": "Aggregator Company Overview",
      "intent": "overview",
      "primary_actions": ["monitor_portfolio"],
      "inputs": ["aggregator_id"],
      "outputs": ["company_status_list"]
    },
    {
      "file": "12_Admin_Question_Editor.py",
      "title": "Admin Question Editor",
      "intent": "editor",
      "primary_actions": ["update_assessment_schema"],
      "inputs": ["question_definitions"],
      "outputs": ["updated_config_json"]
    },
    {
      "file": "13_Admin_User_Manager.py",
      "title": "Admin User Manager",
      "intent": "editor",
      "primary_actions": ["manage_permissions"],
      "inputs": ["user_profiles"],
      "outputs": ["roles_json"]
    },
    {
      "file": "14_Industry_Clustering.py",
      "title": "Industry Clustering",
      "intent": "visualization",
      "primary_actions": ["view_benchmarks"],
      "inputs": ["industry_data"],
      "outputs": ["cluster_maps"]
    },
    {
      "file": "15_API_Diagnostics.py",
      "title": "API Diagnostics",
      "intent": "utility",
      "primary_actions": ["test_connectivity"],
      "inputs": ["api_endpoints"],
      "outputs": ["health_status"]
    }
  ],
  "page_intents_summary": {
    "overview": 4,
    "analysis": 4,
    "editor": 2,
    "visualization": 2,
    "workflow": 3,
    "utility": 2
  },
  "user_journeys": [
    {
      "journey_name": "SME Level 1 Certification",
      "goal": "Complete a basic self-assessment and obtain an initial ESG score.",
      "steps": [
        "Login via 01_Login.py",
        "View status in 02_Dashboard.py",
        "Answer questionnaire in 03_Company_Assessment_Level1.py",
        "View and download report in 09_Reports_Level1.py"
      ]
    },
    {
      "journey_name": "Full Evidence-Based Verification (Level 2)",
      "goal": "Verify self-assessment with external data and documents for final certification.",
      "steps": [
        "Upload supporting files in 05_Document_Uploader.py",
        "Process text in 06_OCR_Processor.py",
        "Execute external risk checks in 07_Media_Checker.py",
        "Run auditor verification in 04_Company_Assessment_Level2.py",
        "Review relationship graph in 08_Graph_Explorer.py",
        "Generate final report in 10_Reports_Level2.py"
      ]
    },
    {
      "journey_name": "Administrative System Maintenance",
      "goal": "Configure the ESG framework and manage system access.",
      "steps": [
        "Manage platform users in 13_Admin_User_Manager.py",
        "Refine ESG indicator set in 12_Admin_Question_Editor.py",
        "Check system health in 15_API_Diagnostics.py"
      ]
    }
  ]
}

docs/esg_project/esg-birru/level_3.json
{
  "modules": [
    {
      "file": "assessment_service.py",
      "responsibility": "Orchestrates the end-to-end ESG assessment lifecycle, including state management for Level 1 and Level 2 tiers.",
      "key_functions": [
        "calculate_scores",
        "update_assessment_status",
        "map_indicators"
      ],
      "assumptions": [
        "Data is persisted in a file-based JSON database before migration to SQL/Neo4j"
      ]
    },
    {
      "file": "ocr_service.py",
      "responsibility": "Handles technical extraction of text from uploaded evidence to support claim verification.",
      "key_functions": [
        "extract_text_from_docs",
        "parse_ocr_results"
      ],
      "assumptions": [
        "Uploaded documents are legible and in supported image or PDF formats"
      ]
    },
    {
      "file": "media_service.py",
      "responsibility": "Aggregates external signals from social media and news APIs to identify risks and sentiment inconsistencies.",
      "key_functions": [
        "crawl_external_sources",
        "analyze_sentiment",
        "detect_contradictions"
      ],
      "assumptions": [
        "External APIs for Twitter, LinkedIn, and news sources are operational"
      ]
    },
    {
      "file": "graph_service.py",
      "responsibility": "Manages relational mapping between companies, documents, and risk entities for traceability.",
      "key_functions": [
        "ingest_nodes",
        "create_edges",
        "query_traceability"
      ],
      "assumptions": [
        "Relationships can be represented as a JSON graph store prior to Neo4j migration"
      ]
    },
    {
      "file": "clustering_service.py",
      "responsibility": "Performs industry-specific benchmarking and grouping for sector-adjusted ESG analysis.",
      "key_functions": [
        "cluster_companies_by_industry",
        "calculate_benchmarks"
      ],
      "assumptions": [
        "Industry taxonomy matches the provided industry_map.json"
      ]
    },
    {
      "file": "report_generator.py",
      "responsibility": "Synthesizes assessment data and LLM-generated explainability narratives into formal certification documents.",
      "key_functions": [
        "generate_pdf",
        "format_narrative",
        "compile_evidence_logs"
      ],
      "assumptions": [
        "LLM services are available for generating explainability text spans"
      ]
    }
  ],
  "functions": {
    "submit_assessment": {
      "inputs": [
        "questionnaire_responses",
        "user_id"
      ],
      "outputs": [
        "basic_score",
        "assessment_id"
      ],
      "side_effects": [
        "updates assessments.json"
      ],
      "business_role": "Converts SME self-declarations into an initial, unverified ESG score."
    },
    "verify_evidence": {
      "inputs": [
        "document_id",
        "indicator_id"
      ],
      "outputs": [
        "confidence_gain_score",
        "verification_status"
      ],
      "side_effects": [
        "links document to claim in graph_store.json"
      ],
      "business_role": "Increases the reliability of an ESG score by anchoring claims to physical evidence."
    },
    "run_risk_screening": {
      "inputs": [
        "company_name",
        "timeframe"
      ],
      "outputs": [
        "risk_flags",
        "sentiment_profile"
      ],
      "side_effects": [
        "logs results in media_checks.json"
      ],
      "business_role": "Detects potential greenwashing or reputational risks not present in self-reported data."
    },
    "generate_explainability": {
      "inputs": [
        "score_data",
        "evidence_links"
      ],
      "outputs": [
        "natural_language_justification"
      ],
      "side_effects": [],
      "business_role": "Provides transparent reasoning for scores to support stakeholder trust and auditability."
    }
  },
  "business_rules": [
    {
      "rule_id": "RULE_AUTH_ROLE_RESTRICTION",
      "description": "Only users with 'Auditor' or 'Admin' roles can execute Level 2 verification checks.",
      "implemented_in": "04_Company_Assessment_Level2.py"
    },
    {
      "rule_id": "RULE_PROGRESSIVE_CERTIFICATION",
      "description": "Level 2 certification requires a completed Level 1 assessment and at least one uploaded evidence document.",
      "implemented_in": "assessment_service.py"
    },
    {
      "rule_id": "RULE_UNCERTAINTY_PENALTY",
      "description": "Self-declared responses without documentary evidence are subject to conservative weighting and missing-data penalties.",
      "implemented_in": "calculate_scores"
    },
    {
      "rule_id": "RULE_MEDIA_CONTRADICTION",
      "description": "Detection of high-risk external signals triggers a mandatory review of the associated ESG indicator score.",
      "implemented_in": "media_service.py"
    },
    {
      "rule_id": "RULE_INDUSTRY_BENCHMARKING",
      "description": "ESG scores must be interpreted relative to industry clusters to avoid one-size-fits-all bias.",
      "implemented_in": "14_Industry_Clustering.py"
    }
  ]
}

docs/esg_project/esg-birru/level_4.json
{
  "data_entities": {
    "users.json": {
      "role": "Stores user credentials, profiles, and assigned permission roles (Admin, Company, Auditor, Aggregator).",
      "used_by": ["auth_utils.py", "01_Login.py", "user_service.py"],
      "critical": true
    },
    "companies.json": {
      "role": "Central registry of SME profiles including industry sector and basic metadata.",
      "used_by": ["02_Dashboard.py", "company_service.py", "11_Aggregator_Company_Overview.py"],
      "critical": true
    },
    "assessments.json": {
      "role": "Primary store for Level 1 self-assessment question responses and basic auto-scores.",
      "used_by": ["03_Company_Assessment_Level1.py", "assessment_service.py", "09_Reports_Level1.py"],
      "critical": true
    },
    "documents.json": {
      "role": "Metadata registry for uploaded evidence files, linking them to specific companies and assessment IDs.",
      "used_by": ["05_Document_Uploader.py", "document_service.py", "04_Company_Assessment_Level2.py"],
      "critical": true
    },
    "media_checks.json": {
      "role": "Stores external risk signals, sentiment analysis results, and contradictions from social media and news scraping.",
      "used_by": ["07_Media_Checker.py", "media_service.py", "10_Reports_Level2.py"],
      "critical": false
    },
    "graph_store.json": {
      "role": "Relational map (pre-Neo4j) connecting company claims to physical evidence and identified risks for traceability.",
      "used_by": ["08_Graph_Explorer.py", "graph_service.py", "graph_utils.py"],
      "critical": true
    },
    "industry_map.json": {
      "role": "Configuration file defining industry taxonomies and sector-specific benchmarking parameters.",
      "used_by": ["14_Industry_Clustering.py", "clustering_service.py"],
      "critical": false
    }
  },
  "data_lineage": {
    "basic_esg_score": {
      "source": "assessments.json (Level 1 responses)",
      "computed_by": "assessment_service.py (auto-score logic)",
      "used_in": ["02_Dashboard.py", "09_Reports_Level1.py", "04_Company_Assessment_Level2.py"]
    },
    "verified_esg_score": {
      "source": "basic_esg_score + ocr_results.json + media_checks.json",
      "computed_by": "assessment_service.py (evidence-based weighting/verification)",
      "used_in": ["10_Reports_Level2.py", "11_Aggregator_Company_Overview.py"]
    },
    "risk_flags": {
      "source": "external News/Social APIs (Twitter, LinkedIn, etc.)",
      "computed_by": "media_service.py (sentiment/contradiction detection)",
      "used_in": ["07_Media_Checker.py", "graph_store.json", "10_Reports_Level2.py"]
    },
    "confidence_level": {
      "source": "documents.json + graph_store.json",
      "computed_by": "document_service.py (linkage density between claims and evidence)",
      "used_in": ["04_Company_Assessment_Level2.py", "10_Reports_Level2.py"]
    },
    "industry_benchmarks": {
      "source": "companies.json + industry_map.json",
      "computed_by": "clustering_service.py (sector-adjusted normalization)",
      "used_in": ["14_Industry_Clustering.py"]
    }
  },
  "system_assumptions": [
    "Initial data persistence is reliably handled by file-based JSON storage prior to migration to Neo4j or SQL.",
    "External third-party APIs (Twitter/X, Facebook, LinkedIn, News) are available and provide readable data for media checking.",
    "LLM services are accessible for generating natural language explainability narratives for ESG scores.",
    "SME self-reported data serves as the foundational truth for the Level 1 certification tier.",
    "Uploaded evidence documents are of sufficient quality for OCR extraction via PaddleOCR or Tesseract.",
    "User roles (Admin, Company, Auditor, Aggregator) are strictly enforced at the UI and service layers.",
    "The 30-question ESG schema provides sufficient coverage for initial SME sustainability assessment."
  ]
}

docs/esg_project/esg-birru/level_5.json
{
  "page_module_traceability": {
    "01_Login.py": {
      "modules_used": [
        "auth_utils.py",
        "user_service.py",
        "auth_api.py"
      ],
      "functions_called": [
        "authenticate_user",
        "manage_roles"
      ]
    },
    "02_Dashboard.py": {
      "modules_used": [
        "company_service.py",
        "assessment_service.py",
        "charts.py"
      ],
      "functions_called": [
        "get_company_summary",
        "view_own_reports"
      ]
    },
    "03_Company_Assessment_Level1.py": {
      "modules_used": [
        "assessment_service.py",
        "llm_explainability",
        "data_access.py"
      ],
      "functions_called": [
        "submit_assessment",
        "calculate_scores",
        "generate_level1_explainability"
      ]
    },
    "04_Company_Assessment_Level2.py": {
      "modules_used": [
        "assessment_service.py",
        "document_service.py",
        "media_service.py",
        "graph_service.py"
      ],
      "functions_called": [
        "verify_documents",
        "run_level2_checks",
        "link_evidence_to_claim"
      ]
    },
    "05_Document_Uploader.py": {
      "modules_used": [
        "file_utils.py",
        "document_service.py"
      ],
      "functions_called": [
        "upload_documents",
        "store_raw_file"
      ]
    },
    "06_OCR_Processor.py": {
      "modules_used": [
        "ocr_utils.py",
        "ocr_service.py",
        "ocr_result_model.py"
      ],
      "functions_called": [
        "extract_text_from_docs",
        "parse_ocr_results"
      ]
    },
    "07_Media_Checker.py": {
      "modules_used": [
        "media_utils.py",
        "media_service.py",
        "social_scraper",
        "news_scraper"
      ],
      "functions_called": [
        "crawl_external_sources",
        "analyze_sentiment",
        "detect_contradictions"
      ]
    },
    "08_Graph_Explorer.py": {
      "modules_used": [
        "graph_utils.py",
        "graph_service.py",
        "graph_reasoning"
      ],
      "functions_called": [
        "query_traceability",
        "ingest_nodes",
        "traverse_relationships"
      ]
    },
    "09_Reports_Level1.py": {
      "modules_used": [
        "report_generator.py",
        "report_api.py"
      ],
      "functions_called": [
        "generate_pdf",
        "view_all_reports"
      ]
    },
    "10_Reports_Level2.py": {
      "modules_used": [
        "report_generator.py",
        "media_service.py",
        "assessment_service.py"
      ],
      "functions_called": [
        "generate_final_report",
        "compile_evidence_logs"
      ]
    },
    "11_Aggregator_Company_Overview.py": {
      "modules_used": [
        "company_service.py",
        "assessment_service.py",
        "tables.py"
      ],
      "functions_called": [
        "view_company_status",
        "download_company_reports"
      ]
    },
    "12_Admin_Question_Editor.py": {
      "modules_used": [
        "assessment_service.py",
        "assessment_model.py"
      ],
      "functions_called": [
        "edit_questions",
        "update_assessment_schema"
      ]
    },
    "13_Admin_User_Manager.py": {
      "modules_used": [
        "user_service.py",
        "user_model.py"
      ],
      "functions_called": [
        "manage_users",
        "edit_permissions"
      ]
    },
    "14_Industry_Clustering.py": {
      "modules_used": [
        "clustering.py",
        "clustering_service.py"
      ],
      "functions_called": [
        "cluster_companies_by_industry",
        "calculate_benchmarks"
      ]
    },
    "15_API_Diagnostics.py": {
      "modules_used": [
        "auth_api.py",
        "ocr_api.py",
        "media_api.py",
        "graph_api.py"
      ],
      "functions_called": [
        "test_connectivity",
        "check_api_health"
      ]
    }
  },
  "architecture_responsibilities": {
    "UI": [
      "Streamlit multi-page routing and state management",
      "Role-based UI access control (Admin, Company, Auditor, Aggregator)",
      "Reusable presentation components (charts, tables, layout cards)"
    ],
    "Logic": [
      "Two-tier ESG certification pipeline (Level 1 self-assessment and Level 2 evidence-based)",
      "Business rule enforcement for scoring and validation",
      "Orchestration of document-to-claim verification services"
    ],
    "Data": [
      "File-based JSON database for initial persistence (users, companies, assessments)",
      "Graph database management (Neo4j migration paths and relational mapping)",
      "Evidence storage and metadata tracking in graph and document stores"
    ],
    "AI": [
      "OCR text extraction and processing from PDF/Image evidence",
      "Media intelligence including aspect-based sentiment analysis (ABSA) and risk detection",
      "Natural language narrative generation for ESG explainability using LLMs",
      "Industry-specific clustering for sector-adjusted benchmarking"
    ],
    "Documentation": [
      "Automated PDF report generation for Level 1 and Level 2 certificates",
      "Audit logging and certification lifecycle tracking",
      "System mapping to research questions and methodology for academic/thesis alignment"
    ]
  }
}

docs/esg_project/esg-birru/level_7.json
{
  "domain_glossary": {
    "ESG": "Environmental, Social, and Governance criteria used to evaluate a company’s sustainability and ethical impact.",
    "SME": "Small and Medium-sized Enterprises; the primary target demographic for this certification framework.",
    "Level 1 Certification": "An initial certification tier based on self-declared responses to a 30-question ESG schema.",
    "Level 2 Certification": "An advanced certification tier requiring external evidence, OCR-processed documents, and media intelligence for verification.",
    "ABSA": "Aspect-Based Sentiment Analysis, used to evaluate media signals relative to specific ESG indicators.",
    "Neuro-symbolic": "A hybrid AI approach combining neural networks for NLP/Sentiment with symbolic logic for ESG scoring rules.",
    "Greenwashing": "The risk of companies providing misleading or unverified claims about their environmental practices, mitigated here by Level 2 verification.",
    "Aggregator": "A system role that allows monitoring and report downloading for a portfolio of companies.",
    "Knowledge Graph": "A relational representation of companies, assessment claims, evidence documents, and external risk signals.",
    "Explainability (XAI)": "Natural language narratives generated to justify ESG scores to stakeholders."
  },
  "concept_graph": {
    "ESG_Certification_Framework": [
      "Level_1_Self_Assessment",
      "Level_2_Evidence_Verification",
      "SME_Specific_Indicators"
    ],
    "Evidence_Processing_Pipeline": [
      "Document_OCR",
      "Claim_Evidence_Matching",
      "Media_Sentiment_Analysis",
      "Contradiction_Detection"
    ],
    "System_Governance": [
      "Multi_Role_Access_Control",
      "Audit_Logging",
      "Certification_Lifecycle_Management"
    ],
    "Data_Intelligence": [
      "Knowledge_Graph_Reasoning",
      "Industry_Clustering_Benchmarking",
      "Explainable_AI_Narratives"
    ]
  },
  "documentation_gaps": [
    {
      "target": "ai_modules/stance/",
      "issue": "Specific implementation details for stance detection logic are missing from the current code dump."
    },
    {
      "target": "backend/db/migrations/",
      "issue": "Migration scripts for the transition from JSON-based storage to SQL/Neo4j are referenced as future work but not detailed."
    },
    {
      "target": "ai_modules/graph_reasoning/",
      "issue": "The logic for traversals and dependency tracing is conceptually outlined but not explicitly documented at the function level."
    },
    {
      "target": "backend/db/json_db/risk_timeseries.json",
      "issue": "The internal schema for longitudinal risk tracking is listed but its calculation methodology is not fully explained."
    }
  ]
}