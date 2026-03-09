st.header("🔢 Erdos Number Analysis")
run_erdos = st.button("Run Erdos Analysis")

if run_erdos:
    start_time = time()

    degrees = dict(graph.degree())
    erdos_node = max(degrees, key=degrees.get)

    erdos_numbers = nx.shortest_path_length(graph, source=erdos_node)
    df_ner["erdos_number"] = df_ner["id"].map(erdos_numbers).fillna(float("inf"))

    reachable = df_ner[df_ner["erdos_number"] != float("inf")]

    st.write(
        f"""
**Erdos node:** {erdos_node}  
Min: {reachable['erdos_number'].min()}  
Max: {reachable['erdos_number'].max()}  
Avg: {reachable['erdos_number'].mean():.2f}  
Unreachable nodes: {len(df_ner)-len(reachable)}
"""
    )

    fig, ax = plt.subplots()
    ax.hist(reachable["erdos_number"], bins=10, edgecolor="black")
    ax.set_title("Erdos Number Distribution")
    st.pyplot(fig)

    end_time = time()
    st.success(
        f"Erdos analysis completed in {end_time-start_time:.2f}s "
        f"({(end_time-start_time)/60:.2f} min)"
    )
