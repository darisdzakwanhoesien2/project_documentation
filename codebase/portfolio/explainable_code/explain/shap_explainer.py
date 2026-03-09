# explain/shap_explainer.py

import shap
import pandas as pd
import matplotlib.pyplot as plt


class ShapExplainer:
    """
    Wrapper around SHAP for tree-based models.
    """

    def __init__(self, model, X_background: pd.DataFrame):
        self.model = model
        self.X_background = X_background
        self.explainer = shap.TreeExplainer(model)

    def compute_shap_values(self, X: pd.DataFrame):
        return self.explainer.shap_values(X)

    def global_summary_plot(self, X: pd.DataFrame):
        """
        Bar-style global feature importance
        """
        shap_values = self.compute_shap_values(X)

        plt.figure()
        shap.summary_plot(
            shap_values,
            X,
            plot_type="bar",
            show=False
        )
        return plt.gcf()

    def local_force_plot(self, X_row: pd.DataFrame):
        """
        Single-row explanation
        """
        shap_values = self.compute_shap_values(X_row)

        return shap.force_plot(
            self.explainer.expected_value,
            shap_values[0],
            X_row,
            matplotlib=True,
            show=False
        )
