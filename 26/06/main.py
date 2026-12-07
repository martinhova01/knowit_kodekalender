import time


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = (
            open(self.filename, encoding="utf-8")
            .read()
            .rstrip()
            .replace("\n", "")
            .replace(" ", "")
        )
        self.sword = "FIDES" if self.test else "FIDELITAS"
        self.shifts = [7, 2, 27, 31] if self.test else [8, 10, 542, 6]
        self.alph = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def solve(self):

        sword_start = self.data.index(self.sword)

        res = ""
        for i in range(len(self.data)):
            res += self.alph[
                (self.alph.index(self.data[i]) + self.shifts[i % len(self.shifts)])
                % len(self.alph)
            ]

        encrypted_sword = res[sword_start : sword_start + len(self.sword)]

        rune = sum((self.alph.index(x) + 1) for x in res) % 5
        return f"{encrypted_sword} {rune}"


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
