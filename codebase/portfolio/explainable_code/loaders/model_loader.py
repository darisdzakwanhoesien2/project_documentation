# loaders/model_loader.py

import joblib
from pathlib import Path
import streamlit as st

SUPPORTED_EXTENSIONS = [".pkl", ".joblib"]


def load_model(
    model_path: str = "models/model.joblib",
    silent: bool = False
):
    """
    Load a trained ML model from disk.
    Supports LightGBM, XGBoost, CatBoost (via joblib/pickle).

    Returns:
        model: trained model object
    """

    path = Path(model_path)

    if not path.exists():
        msg = f"❌ Model file not found: {model_path}"
        if silent:
            raise FileNotFoundError(msg)
        st.error(msg)
        st.stop()

    if path.suffix not in SUPPORTED_EXTENSIONS:
        msg = f"❌ Unsupported model format: {path.suffix}"
        if silent:
            raise ValueError(msg)
        st.error(msg)
        st.stop()

    try:
        model = joblib.load(path)
    except Exception as e:
        msg = f"❌ Failed to load model: {e}"
        if silent:
            raise RuntimeError(msg)
        st.error(msg)
        st.stop()

    if not silent:
        st.success(f"✅ Model loaded: `{path.name}`")

    return model


def detect_model_type(model) -> str:
    """
    Identify model family for explainability logic.
    """

    name = model.__class__.__name__.lower()

    if "lgbm" in name or "lightgbm" in name:
        return "lightgbm"
    if "xgb" in name:
        return "xgboost"
    if "catboost" in name:
        return "catboost"

    return "unknown"
