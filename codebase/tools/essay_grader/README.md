essay_grader/
│
├── config/                  # Configuration files
│   ├── grading_rubrics/     # Rubric definitions (JSON)
│   │   ├── gmat.json        # GMAT essay scoring criteria
│   │   ├── gre.json         # GRE essay scoring criteria
│   │   └── scholarship.json # Scholarship essay scoring criteria
│   └── models/              # Fine-tuned NLP models (optional)
│       └── essay_scoring.pth  # Saved PyTorch model weights
│
├── data/                    # Sample essays & datasets
│   ├── sample_essays/
│   │   ├── gmat_sample.txt
│   │   └── gre_sample.txt
│   └── labeled_data/        # Labeled training data (if fine-tuning)
│       └── train.json
│
├── src/                     # Core Python scripts
│   ├── app.py               # Streamlit frontend
│   ├── nlp_utils.py         # NLP preprocessing & feature extraction
│   ├── model_trainer.py     # Model training/fine-tuning (optional)
│   └── grader.py            # Main grading logic
│
├── static/                  # Static files (images, CSS)
│   └── style.css            # Custom styling for Streamlit
│
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
