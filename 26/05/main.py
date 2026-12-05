import time

import networkx
import numpy as np


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()

    def solve(self):
        grid = self.data.splitlines()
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
        return len(list(comps)), max(len(c) for c in comps)


def main():
    start = time.perf_counter()

    s = Solution(test=True)
    print("--TEST--")
    print(f"Result: {s.solve()}")

    s = Solution()
    print("--MAIN--")
    print(f"Result: {s.solve()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


main()
