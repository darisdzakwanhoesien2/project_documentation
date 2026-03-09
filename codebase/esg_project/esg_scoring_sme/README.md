🌱 ESG_App_Project/
├── README.md
│
├── 📂 esg_scoring_sme/    # 💻 Hugging Face Space backend (model inference API)
│   ├── app.py             # FastAPI/Gradio backend (serves /predict endpoint)
│   ├── requirements.txt                # Hugging Face dependencies
│   └── README.md              # Hugging Face Space README (shown on Space page)
│
├── 📂 esg_scoring_sme_app/    # 🧠 Streamlit frontend app (main app for SMEs)
│   ├── app.py                          # Streamlit entry point
│   ├── requirements.txt                # Streamlit dependencies
│   ├── 📂 data/
│   │   ├── questions.json              # 30 ESG questions
│   │   └── responses.db                # (Optional) store responses
│   ├── 📂 models/                      # Local fallback models (optional)
│   │   ├── esg_classifier.pt
│   │   └── fact_checker.pt
│   ├── 📂 utils/                       # Shared helper scripts
│   │   ├── scoring.py
│   │   ├── verify.py
│   │   ├── external_validation.py
│   │   ├── visualization.py
│   │   └── api_helpers.py              # Connects to Hugging Face API
│   ├── config.json                     # Settings (HF endpoint, API key, etc.)
│   └── README.md
│
└── .gitignore
