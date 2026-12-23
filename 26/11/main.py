import time
from collections import deque


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()
        self.threads = (
            [15 % 13, 1, 16 % 13, 28 % 13]
            if self.test
            else [29 % 13, 43 % 13, 46 % 13, 55 % 13]
        )

        self.word = "MEL" if self.test else "TENACITAS"

        self.alph = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def solve(self):

        letters = []
        for line in self.data.splitlines():
            letters.append(deque(line.split(": ")[1]))

        i = 0
        res = ""
        while any(len(letters[i]) > 0 for i in range(len(letters))):
            for _ in range(self.threads[i]):
                if not letters[i]:
                    break
                res += letters[i].popleft()
            i = (i + 1) % len(letters)

        pos = res.index(self.word) + 1

        s = 0
        for i, c in enumerate(res):
            s += (self.alph.index(c) + 1) * (i + 1)

        rest = s % 7

        return f"{pos} {rest}"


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
