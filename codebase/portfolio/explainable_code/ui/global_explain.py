import shap
import streamlit as st
import matplotlib.pyplot as plt

def render_global(model, X):
    st.subheader("📊 Global Feature Importance")

    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(X)

    fig, ax = plt.subplots()
    shap.summary_plot(shap_values, X, plot_type="bar", show=False)
    st.pyplot(fig)