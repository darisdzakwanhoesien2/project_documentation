# explain/feature_importance.py

import pandas as pd
import matplotlib.pyplot as plt


def get_feature_importance(model, feature_names):
    """
    Extract native feature importance from tree models.
    """

    if hasattr(model, "feature_importances_"):
        importances = model.feature_importances_
    elif hasattr(model, "get_feature_importance"):
        importances = model.get_feature_importance()
    else:
        raise ValueError("Model does not expose feature importance.")

    return pd.DataFrame({
        "feature": feature_names,
        "importance": importances
    }).sort_values("importance", ascending=False)


def plot_feature_importance(df: pd.DataFrame, top_k: int = 20):
    """
    Horizontal bar chart
    """

    df = df.head(top_k)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(df["feature"], df["importance"])
    ax.invert_yaxis()
    ax.set_title("Feature Importance")
    ax.set_xlabel("Importance")

    return fig
