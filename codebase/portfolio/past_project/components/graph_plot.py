import networkx as nx
import matplotlib.pyplot as plt

def plot_graph(G):
    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(
        G, pos,
        node_size=50,
        alpha=0.7,
        edge_color="gray"
    )
    return plt