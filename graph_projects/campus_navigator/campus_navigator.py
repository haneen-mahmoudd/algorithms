import heapq
import sys

ROADS = [
    ("Gate", "Library", 4),
    ("Gate", "Cafeteria", 2),
    ("Cafeteria", "Library", 1),
    ("Cafeteria", "Lab", 8),
    ("Library", "Lab", 5),
    ("Library", "Hall", 10),
    ("Lab", "Hall", 3),
]


def build_graph(roads):
    graph = {}
    for a, b, distance in roads:
        if distance < 0:
            raise ValueError("distances must not be negative")
        graph.setdefault(a, []).append((b, distance))
        graph.setdefault(b, []).append((a, distance))
    return graph


def shortest_path(graph, start, target):
    dist = {start: 0}
    parent = {start: None}
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:
            continue
        if node == target:
            break
        for neighbor, weight in graph[node]:
            new_d = d + weight
            if neighbor not in dist or new_d < dist[neighbor]:
                dist[neighbor] = new_d
                parent[neighbor] = node
                heapq.heappush(heap, (new_d, neighbor))
    if target not in dist:
        return None, None
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1], dist[path[0]]


if __name__ == "__main__":
    start, target = sys.argv[1:3] if len(sys.argv) >= 3 else ("Gate", "Hall")
    graph = build_graph(ROADS)
    if start not in graph or target not in graph:
        sys.exit("Unknown building")
    path, distance = shortest_path(graph, start, target)
    if path is None:
        print("No route")
    else:
        print(" -> ".join(path))
        print(f"Distance: {distance}")
