from scipy.stats import pearsonr

st.header("📐 Pearson Correlation Analysis")
run_corr = st.button("Run Correlation Analysis")

if run_corr:
    start_time = time()

    results = {
        "Retweet vs Like": pearsonr(df_ner["retweet_count"], df_ner["like_count"]),
        "Reply vs Like": pearsonr(df_ner["reply_count"], df_ner["like_count"]),
        "Retweet vs Token": pearsonr(df_ner["retweet_count"], df_ner["token_count"]),
        "Reply vs Token": pearsonr(df_ner["reply_count"], df_ner["token_count"]),
        "Like vs Token": pearsonr(df_ner["like_count"], df_ner["token_count"]),
    }

    st.table([
        {"Pair": k, "Correlation": v[0], "p-value": v[1]}
        for k, v in results.items()
    ])

    end_time = time()
    st.success(
        f"Correlation analysis completed in {end_time-start_time:.2f}s "
        f"({(end_time-start_time)/60:.2f} min)"
    )
