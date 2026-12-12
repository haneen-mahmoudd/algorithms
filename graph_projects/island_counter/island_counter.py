GRID = [
    "11000",
    "11000",
    "00100",
    "00011",
]


def flood(grid, visited, row, col):
    stack = [(row, col)]
    visited[row][col] = True
    while stack:
        r, c = stack.pop()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < len(grid)
                and 0 <= nc < len(grid[nr])
                and grid[nr][nc] == "1"
                and not visited[nr][nc]
            ):
                visited[nr][nc] = True
                stack.append((nr, nc))


def count_islands(grid):
    visited = [[False] * len(row) for row in grid]
    islands = 0
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == "1" and not visited[r][c]:
                flood(grid, visited, r, c)
                islands += 1
    return islands


if __name__ == "__main__":
    print(f"Result: {count_islands(GRID)} islands")
