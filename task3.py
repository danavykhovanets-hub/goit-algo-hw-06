from task1 import create_graph

def to_weighted_adj(G):
    graph = {}
    for node in G.nodes():
        graph[node] = {}
        for neighbor in G.neighbors(node):
            graph[node][neighbor] = G[node][neighbor]["weight"]
    return graph


def dijkstra(graph, start):
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    unvisited = list(graph.keys())

    while unvisited:
        current_vertex = min(unvisited, key=lambda vertex: distances[vertex])

        if distances[current_vertex] == float('infinity'):
            break

        for neighbor, weight in graph[current_vertex].items():
            distance = distances[current_vertex] + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance

        unvisited.remove(current_vertex)

    return distances


if __name__ == "__main__":
    G = create_graph()
    graph = to_weighted_adj(G)

    start = "A"
    result = dijkstra(graph, start)

    print(f"Shortest distances from {start}:")
    for node in sorted(result):
        print(f"{node}: {result[node]}")