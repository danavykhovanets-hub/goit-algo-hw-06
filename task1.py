import networkx as nx
import matplotlib.pyplot as plt

def create_graph():
    G = nx.Graph()

    # умовні локації містаце
    G.add_nodes_from(["A", "B", "C", "D", "E", "F", "G", "H"])

    # weight = "довжина" / "відстань" (умовні одиниці)
    G.add_weighted_edges_from([
        ("A", "B", 2),
        ("A", "C", 4),
        ("A", "D", 7),
        ("B", "C", 1),
        ("B", "E", 3),
        ("C", "F", 5),
        ("D", "F", 2),
        ("D", "G", 4),
        ("E", "F", 1),
        ("F", "H", 3),
        ("G", "H", 2),
    ])

    return G


def analyze_graph(G):
    num_nodes = G.number_of_nodes()
    num_edges = G.number_of_edges()
    is_connected = nx.is_connected(G)

    print("Nodes:", num_nodes)
    print("Edges:", num_edges)
    print("Connected:", is_connected)

    print("\nDegrees:")
    for node, degree in G.degree():
        print(f"{node}: {degree}")


def visualize_graph(G):
    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(9, 6))

    nx.draw(G, pos, with_labels=True, node_size=1200)
    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.title("Task 1: Graph (weights = distance)")
    plt.show()


if __name__ == "__main__":
    G = create_graph()
    analyze_graph(G)
    visualize_graph(G)
