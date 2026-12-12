import re
import sys
from pathlib import Path

EXAMPLE = {"a": "import b", "b": "import c", "c": "import a"}
IMPORT = re.compile(r"^\s*import\s+(.+)$", re.MULTILINE)
FROM = re.compile(r"^\s*from\s+([\w.]+)\s+import", re.MULTILINE)


def parse_imports(source, modules):
    names = []
    for line in IMPORT.findall(source):
        names += [part.split()[0].split(".")[0] for part in line.split(",") if part.strip()]
    names += [module.split(".")[0] for module in FROM.findall(source)]
    return [name for name in dict.fromkeys(names) if name in modules]


def build_graph(files):
    return {name: parse_imports(source, files) for name, source in files.items()}


def find_cycle(graph):
    color = dict.fromkeys(graph, "white")
    path = []

    def visit(node):
        color[node] = "gray"
        path.append(node)
        for imported in graph[node]:
            if color[imported] == "gray":
                return path[path.index(imported):] + [imported]
            if color[imported] == "white":
                cycle = visit(imported)
                if cycle:
                    return cycle
        path.pop()
        color[node] = "black"
        return None

    for node in graph:
        if color[node] == "white":
            cycle = visit(node)
            if cycle:
                return cycle
    return None


def load_project(folder):
    return {file.stem: file.read_text() for file in Path(folder).glob("*.py")}


if __name__ == "__main__":
    files = load_project(sys.argv[1]) if len(sys.argv) > 1 else EXAMPLE
    cycle = find_cycle(build_graph(files))
    if cycle:
        print("Cycle: " + " -> ".join(cycle))
    else:
        print("No circular imports")
