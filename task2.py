from collections import deque
from task1 import create_graph

def to_adj_list(G):
    graph = {}
    for node in G.nodes():
        graph[node] = list(G.neighbors(node))
    return graph


# ---------- BFS  ----------
def bfs_iterative(graph, start):
    visited = set()
    queue = deque([start])
    order = []

    while queue:
        vertex = queue.popleft()
        if vertex not in visited:
            order.append(vertex)
            visited.add(vertex)
            # як в твоєму коді: додаємо сусідів яких ще не відвідали
            queue.extend(set(graph[vertex]) - visited)

    return order


# ---------- DFS  ----------
def dfs_recursive(graph, vertex, visited=None, order=None):
    if visited is None:
        visited = set()
    if order is None:
        order = []

    visited.add(vertex)
    order.append(vertex)

    for neighbor in graph[vertex]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, order)

    return order


if __name__ == "__main__":
    G = create_graph()
    graph = to_adj_list(G)

    start = "A"
    bfs_path = bfs_iterative(graph, start)
    dfs_path = dfs_recursive(graph, start)

    print("BFS order:", bfs_path)
    print("DFS order:", dfs_path)