from collections import deque
import networkx as nx
import matplotlib.pyplot as plt

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.adj = [[] for _ in range(vertices)]

    def add_edge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)

    def bfs(self, start, goal):
        visited = [False] * self.V
        queue = deque([(start, [start])])
        visited[start] = True
        while queue:
            node, path = queue.popleft()
            if node == goal:
                return path
            for neighbor in self.adj[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append((neighbor, path + [neighbor]))
        return None

    def dfs(self, start, goal):
        visited = [False] * self.V
        stack = [(start, [start])]
        while stack:
            node, path = stack.pop()
            if node == goal:
                return path
            if not visited[node]:
                visited[node] = True
                for neighbor in reversed(self.adj[node]):
                    if not visited[neighbor]:
                        stack.append((neighbor, path + [neighbor]))
        return None

    def iddfs(self, start, goal, max_depth):
        for depth in range(max_depth + 1):
            path = self.dls(start, goal, depth, [start])
            if path:
                return path
        return None

    def dls(self, node, goal, limit, path):
        if node == goal:
            return path
        if limit <= 0:
            return None
        for neighbor in self.adj[node]:
            new_path = self.dls(neighbor, goal, limit - 1, path + [neighbor])
            if new_path:
                return new_path
        return None

def draw_graph(vertices, edges, path=None, pos=None):
    G = nx.Graph()
    G.add_nodes_from(range(vertices))
    for u, v in edges:
        G.add_edge(u, v)

    # Fixed layout for consistency
    if pos is None:
        pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(6, 4))
    nx.draw(G, pos, with_labels=True, node_color='skyblue',
            edge_color='gray', node_size=800, font_size=14)

    if path:
        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=path_edges,
                               edge_color='red', width=2)

    plt.savefig("static/graph.png")
    plt.close()
    return pos