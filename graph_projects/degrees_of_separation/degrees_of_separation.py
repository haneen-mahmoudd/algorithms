from collections import deque

FRIENDSHIPS = ["A-B", "B-C", "C-D", "A-E", "E-D"]


def load_graph(pairs):
    graph = {}
    for pair in pairs:
        a, b = pair.split("-")
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set()).add(a)
    return graph


def bfs(graph, source):
    dist = {source: 0}
    parent = {source: None}
    queue = deque([source])
    while queue:
        person = queue.popleft()
        for friend in sorted(graph[person]):
            if friend not in dist:
                dist[friend] = dist[person] + 1
                parent[friend] = person
                queue.append(friend)
    return dist, parent


def chain(parent, target):
    people = []
    while target is not None:
        people.append(target)
        target = parent[target]
    return people[::-1]


def average_distance(graph, sources):
    total = count = 0
    for source in sources:
        dist, _ = bfs(graph, source)
        for person, d in dist.items():
            if person != source:
                total += d
                count += 1
    return total / count


if __name__ == "__main__":
    graph = load_graph(FRIENDSHIPS)
    dist, parent = bfs(graph, "A")
    if "D" in dist:
        print(f"Distance from A to D = {dist['D']}")
        print("Chain: " + ", ".join(chain(parent, "D")))
    else:
        print("A and D are not connected")
    sample = ["A", "C"]
    print(f"Average distance from {sample}: {average_distance(graph, sample):.2f}")
