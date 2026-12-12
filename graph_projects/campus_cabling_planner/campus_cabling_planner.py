import heapq

BUILDINGS = ["A", "B", "C", "D", "E", "F"]
CABLES = [
    ("A", "B", 4),
    ("A", "C", 3),
    ("B", "C", 2),
    ("B", "D", 5),
    ("C", "D", 7),
    ("C", "E", 6),
    ("D", "E", 1),
    ("D", "F", 8),
    ("E", "F", 4),
]


def find(parent, node):
    while parent[node] != node:
        parent[node] = parent[parent[node]]
        node = parent[node]
    return node


def kruskal(nodes, edges):
    parent = {node: node for node in nodes}
    chosen = []
    for u, v, cost in sorted(edges, key=lambda edge: edge[2]):
        root_u, root_v = find(parent, u), find(parent, v)
        if root_u != root_v:
            parent[root_u] = root_v
            chosen.append((u, v, cost))
    return chosen


def prim(nodes, edges, start):
    graph = {node: [] for node in nodes}
    for u, v, cost in edges:
        graph[u].append((cost, v, u))
        graph[v].append((cost, u, v))
    visited = {start}
    heap = list(graph[start])
    heapq.heapify(heap)
    chosen = []
    while heap and len(visited) < len(nodes):
        cost, v, u = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        chosen.append((u, v, cost))
        for edge in graph[v]:
            if edge[1] not in visited:
                heapq.heappush(heap, edge)
    return chosen


def report(name, cables):
    print(name)
    for u, v, cost in cables:
        print(f"  {u} - {v}: {cost}")
    print(f"  {len(cables)} cables, total {sum(cost for _, _, cost in cables)}")


if __name__ == "__main__":
    report("Kruskal", kruskal(BUILDINGS, CABLES))
    report("Prim", prim(BUILDINGS, CABLES, "A"))
