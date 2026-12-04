import time


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()

    def find_cycle_length(self, start, rounds, num_rounds, M):

        seen = {}
        vilje = start
        formulas = rounds.split("\n")
        for i in range(num_rounds):
            state = (i % len(formulas), vilje)

            if state in seen:
                return i - seen[state], i, vilje

            seen[state] = i

            a, b = map(int, formulas[i % len(formulas)].split(" "))
            vilje = (vilje * a + b) % M

    def solve(self):

        params, rounds = self.data.split("\n\n")
        params = params.split("\n")
        M = int(params[0].split(" = ")[1])
        start = int(params[1].split(" = ")[1])
        num_rounds = int(params[2].split(" = ")[1])

        cycle_length, i, vilje = self.find_cycle_length(start, rounds, num_rounds, M)

        left = num_rounds - i
        remaining = left % cycle_length

        formulas = rounds.split("\n")
        for j in range(i, i + remaining):
            a, b = map(int, formulas[j % len(formulas)].split(" "))
            vilje = (vilje * a + b) % M

        return vilje, cycle_length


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
