import time


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()

    def solve(self):
        
        owls = []
        for line in self.data.splitlines():
            words = line.split(" ")
            name = words[0] +  " "  + words[1]
            num = int(words[2])
            owls.append((name, num))
        
        sorted_owls = sorted(owls, key=lambda x: x[1])
        
        name = sorted_owls[1 if self.test else 1223]
        
        s = 0
        for i, owl in enumerate(owls):
            diff = abs(i - sorted_owls.index(owl))
            s += diff
        
        return f"{name[0].lower()} {s}"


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
