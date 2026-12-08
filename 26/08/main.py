import time

import networkx as nx


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()

    def solve(self):

        G = nx.Graph()

        for line in self.data.splitlines():
            u, v = line.split("-")
            G.add_edge(u, v)

        return f"{nx.shortest_path_length(G, 'HIET', 'GJEMMESTEDET')} {len(nx.descendants(G, 'HIET'))}"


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
