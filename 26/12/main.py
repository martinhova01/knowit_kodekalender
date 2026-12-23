import re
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
            pattern = r"^(.+?)-(.+?)\s+(\d+)$"
            match = re.match(pattern, line)
            start, end, number = match.groups()
            G.add_edge(start, end, weight=int(number))

        paths = nx.all_shortest_paths(
            G, source="DØREN", target="STILLEROMMET", weight="weight"
        )

        return f"{nx.shortest_path_length(G, source='DØREN', target='STILLEROMMET', weight='weight')} {len(list(paths))}"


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
