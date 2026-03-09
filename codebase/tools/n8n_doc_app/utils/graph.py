import networkx as nx

def build_graph(connections: dict):
    G = nx.DiGraph()

    for src, data in connections.items():
        for branch in data.get("main", []):
            for edge in branch:
                G.add_edge(src, edge["node"])

    return G