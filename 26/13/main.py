import re
import time

from sympy import isprime


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()

    def is_harmonic(self, n):
        return n % self.tverrsum(n) == 0

    def tverrsum(self, n):
        s = 0
        for c in str(n):
            s += int(c)
        return s

    def solve(self):

        harmonic = set()
        for line in self.data.splitlines():
            nums = re.findall(r"\d+", line)
            start, stop = map(int, nums)

            for i in range(start, stop + 1):
                if self.is_harmonic(i):
                    harmonic.add(i)

        largest = 0

        for n in harmonic:
            if isprime(self.tverrsum(n)):
                largest = max(largest, n)

        return f"{len(harmonic)} {largest}"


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
