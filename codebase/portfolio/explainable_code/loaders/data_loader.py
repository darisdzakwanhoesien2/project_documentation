# loaders/data_loader.py

import pandas as pd
import streamlit as st
from pathlib import Path
from typing import Tuple, Optional


def load_data(
    data_path: Optional[str] = "data/sample.csv",
    label_column: Optional[str] = None
) -> Tuple[pd.DataFrame, Optional[pd.Series]]:
    """
    Load dataset for explainability.

    Returns:
        X : feature DataFrame
        y : label Series (if provided)
    """

    uploaded = st.file_uploader(
        "📂 Upload CSV data",
        type=["csv"],
        accept_multiple_files=False
    )

    if uploaded is not None:
        df = pd.read_csv(uploaded)
        st.success("✅ Data loaded from upload")
    else:
        path = Path(data_path)
        if not path.exists():
            st.warning("⚠️ No data uploaded and default file not found.")
            st.stop()
        df = pd.read_csv(path)
        st.info(f"ℹ️ Loaded data from `{path}`")

    if label_column and label_column in df.columns:
        X = df.drop(columns=[label_column])
        y = df[label_column]
    else:
        X = df
        y = None

    st.write("📊 Data Preview", X.head())

    return X, y
