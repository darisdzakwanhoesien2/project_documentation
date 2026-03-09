import networkx as nx
import matplotlib.pyplot as plt

class TripleGraph:
    def __init__(self):
        self.graph = nx.DiGraph()
        self.triples = []

    def add_triple(self, subj, pred, obj):
        self.triples.append((subj, pred, obj))
        self.graph.add_node(subj)
        self.graph.add_node(obj)
        self.graph.add_edge(subj, obj, label=pred)

    def visualize(self, with_labels=True):
        pos = nx.spring_layout(self.graph)
        plt.figure(figsize=(12, 8))
        nx.draw(self.graph, pos, with_labels=with_labels, node_color='lightblue', node_size=2000, font_size=10, font_weight='bold', arrows=True)
        edge_labels = nx.get_edge_attributes(self.graph, 'label')
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=edge_labels, font_color='red')
        plt.title("Triple Graph Visualization")
        plt.show()

    def get_triples(self):
        return self.triples
