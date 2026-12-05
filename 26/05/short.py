import networkx

grid = open("input.txt").read().rstrip().splitlines()
ROWS = len(grid)
COLS = len(grid[0])
G = networkx.Graph()

for y in range(ROWS):
    for x in range(COLS):
        if grid[y][x] != "L":
            continue

        G.add_node((x, y))
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < COLS and 0 <= ny < ROWS and grid[ny][nx] == "L":
                G.add_edge((x, y), (nx, ny))

comps = list(networkx.connected_components(G))
print(len(comps), max(len(c) for c in comps))
