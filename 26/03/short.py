from collections import deque


def bfs(diag=False):
    grid = open("input.txt", "r").read().splitlines()
    R = len(grid)
    C = len(grid[0])
    target = (C - 1, R - 1)
    visited = set()  # x, y, time
    q = deque([(0, 0, 0)])
    while q:
        x, y, t = q.popleft()

        if (x, y, t) in visited:
            continue
        visited.add((x, y, t))

        if (x, y) == target:
            return t

        dirs = [(0, 0), (0, 1), (1, 0), (0, -1), (-1, 0)]
        if diag:
            dirs.extend([(-1, -1), (1, 1), (-1, 1), (1, -1)])

        for dx, dy in dirs:
            nx, ny = x + dx, y + dy

            if nx < 0 or nx >= C or ny < 0 or ny >= R:
                continue

            c = grid[ny][nx]
            if c == "#" or (c == "/" and t % 2 != 1) or (c == "\\" and t % 2 != 0):
                continue

            q.append((nx, ny, t + 1))


print(bfs(), bfs(True))
