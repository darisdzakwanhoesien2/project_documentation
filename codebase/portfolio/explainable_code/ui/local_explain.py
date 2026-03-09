
def render_local(model, X):
    st.subheader("🧑 Individual Prediction Explanation")

    idx = st.slider("Select sample index", 0, len(X)-1, 0)
    sample = X.iloc[[idx]]

    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(sample)

    st.write("Prediction:", model.predict(sample)[0])

    fig = shap.force_plot(
        explainer.expected_value,
        shap_values[0],
        sample,
        matplotlib=True,
        show=False
    )
    st.pyplot(fig)