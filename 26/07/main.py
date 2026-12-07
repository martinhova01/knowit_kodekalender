import re
import time


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()

    def solve(self):

        ranges = []
        for line in self.data.splitlines():
            start, stop = map(int, re.findall(r"\d+", line))
            ranges.append(range(start, stop))

        min_start = min(r.start for r in ranges)
        max_stop = max(r.stop for r in ranges)

        most_busy = 0
        busy = 0
        for i in range(min_start, max_stop):
            s = 0
            for r in ranges:
                if i in r:
                    s += 1
            most_busy = max(most_busy, s)
            if s > 0:
                busy += 1

        return f"{most_busy} {busy}"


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
