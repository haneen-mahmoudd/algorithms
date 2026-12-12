from collections import defaultdict, deque

WORDS = ["hot", "dot", "dog", "lot", "log", "cog"]


def group_by_length(words):
    groups = defaultdict(list)
    for word in words:
        groups[len(word)].append(word)
    return groups


def build_graph(words):
    buckets = defaultdict(list)
    for word in words:
        for i in range(len(word)):
            buckets[word[:i] + "*" + word[i + 1:]].append(word)
    graph = defaultdict(set)
    for bucket in buckets.values():
        for a in bucket:
            for b in bucket:
                if a != b:
                    graph[a].add(b)
    return graph


def ladder(words, start, end):
    candidates = set(group_by_length(words)[len(start)]) | {start}
    graph = build_graph(candidates)
    parent = {start: None}
    queue = deque([start])
    while queue:
        word = queue.popleft()
        if word == end:
            break
        for neighbor in sorted(graph[word]):
            if neighbor not in parent:
                parent[neighbor] = word
                queue.append(neighbor)
    if end not in parent:
        return []
    path = []
    while end is not None:
        path.append(end)
        end = parent[end]
    return path[::-1]


if __name__ == "__main__":
    result = ladder(WORDS, "hit", "cog")
    if result:
        print(", ".join(result))
        print(f"{len(result)} words = {len(result) - 1} changes")
    else:
        print("No ladder exists")
