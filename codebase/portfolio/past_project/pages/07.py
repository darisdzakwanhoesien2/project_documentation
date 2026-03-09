from networkx.algorithms.community import k_clique_communities
from collections import defaultdict

st.header("🔗 k-Plex / Overlapping Communities")
run_kplex = st.button("Run k-Plex Detection")

if run_kplex:
    start_time = time()

    k = 3
    k_cliques = list(k_clique_communities(graph, k))

    mapping = defaultdict(list)
    for i, comm in enumerate(k_cliques):
        for node in comm:
            mapping[node].append(i)

    df_ner["kplex_communities"] = df_ner["id"].apply(lambda x: mapping.get(x, []))

    sizes = [len(c) for c in k_cliques]

    st.write(
        f"Communities: {len(k_cliques)}, "
        f"min={min(sizes, default=0)}, "
        f"max={max(sizes, default=0)}, "
        f"avg={sum(sizes)/len(sizes) if sizes else 0:.2f}"
    )

    fig, ax = plt.subplots()
    ax.hist(sizes, bins=10, edgecolor="black")
    ax.set_title(f"k-Plex Size Distribution (k={k})")
    st.pyplot(fig)

    end_time = time()
    st.success(
        f"k-Plex detection completed in {end_time-start_time:.2f}s "
        f"({(end_time-start_time)/60:.2f} min)"
    )
