import time
from collections import deque


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()

    def bfs(self, diag=False):

        grid = self.data.splitlines()
        R = len(grid)
        C = len(grid[0])

        start = (0, 0, 0)
        target = (C - 1, R - 1)
        visited = set()  # x, y, time

        q = deque([start])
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

    def solve(self):
        return f"{self.bfs()} {self.bfs(True)}"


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
