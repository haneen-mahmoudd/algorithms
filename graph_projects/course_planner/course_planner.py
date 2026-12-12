from collections import deque

PREREQUISITES = [
    ("Prog101", "DataStruct"),
    ("DataStruct", "Algo"),
    ("Math101", "Math201"),
    ("Math201", "Algo"),
]


class CycleFound(Exception):
    def __init__(self, cycle):
        super().__init__(cycle)
        self.cycle = cycle


def build_graph(prerequisites):
    graph = {}
    for before, after in prerequisites:
        graph.setdefault(before, []).append(after)
        graph.setdefault(after, [])
    return graph


def study_order(graph):
    color = {course: "white" for course in graph}
    path = []
    order = deque()

    def visit(course):
        color[course] = "gray"
        path.append(course)
        for following in graph[course]:
            if color[following] == "gray":
                raise CycleFound(path[path.index(following):] + [following])
            if color[following] == "white":
                visit(following)
        path.pop()
        color[course] = "black"
        order.appendleft(course)

    for course in graph:
        if color[course] == "white":
            visit(course)
    return list(order)


def plan(prerequisites):
    try:
        print("Study order: " + ", ".join(study_order(build_graph(prerequisites))))
    except CycleFound as error:
        print("Impossible plan, cycle: " + " -> ".join(error.cycle))


if __name__ == "__main__":
    plan(PREREQUISITES)
    plan(PREREQUISITES + [("Algo", "Prog101")])
