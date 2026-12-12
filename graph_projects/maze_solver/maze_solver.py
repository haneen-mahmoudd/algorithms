from collections import deque

MAZE = """S..#
##..
...E"""


def parse(text):
    grid = [list(row) for row in text.splitlines()]
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == "S":
                start = (r, c)
            elif cell == "E":
                end = (r, c)
    return grid, start, end


def neighbors(grid, cell):
    r, c = cell
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#":
            yield nr, nc


def solve(grid, start, end, use_stack):
    frontier = deque([(start, None)])
    parent = {}
    explored = 0
    while frontier:
        cell, previous = frontier.pop() if use_stack else frontier.popleft()
        if cell in parent:
            continue
        parent[cell] = previous
        explored += 1
        if cell == end:
            break
        for neighbor in neighbors(grid, cell):
            if neighbor not in parent:
                frontier.append((neighbor, cell))
    if end not in parent:
        return [], explored
    path = []
    while end is not None:
        path.append(end)
        end = parent[end]
    return path[::-1], explored


def draw(grid, path):
    canvas = [row[:] for row in grid]
    for r, c in path[1:-1]:
        canvas[r][c] = "*"
    return "\n".join("".join(row) for row in canvas)


if __name__ == "__main__":
    grid, start, end = parse(MAZE)
    for name, use_stack in (("BFS", False), ("DFS", True)):
        path, explored = solve(grid, start, end, use_stack)
        print(name)
        if path:
            print(draw(grid, path))
            print(f"Path: {len(path) - 1} moves, explored {explored} cells")
        else:
            print(f"No path, explored {explored} cells")
        print()
