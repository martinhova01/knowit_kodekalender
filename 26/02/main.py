import time


def rot90(x, y, clock_wise=True) -> tuple[int, int]:
    return (-y, x) if clock_wise else (y, -x)


def manhattanDist(x1, y1, x2, y2) -> int | float:
    return abs(x1 - x2) + abs(y1 - y2)


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()

    def solve(self):
        x, y = 0, 0
        facing = 0, -1
        visited = {(0, 0)}  # (x, y)
        sword = None
        for comand in self.data.split(", "):
            direction, steps = comand[0], comand[1:]
            if direction == "H":
                facing = rot90(*facing, clock_wise=True)
            elif direction == "V":
                facing = rot90(*facing, clock_wise=False)

            for _ in range(int(steps)):
                x += facing[0]
                y += facing[1]
                if (x, y) in visited and sword is None:
                    print(f"Found sword at: {(x, y)}")
                    sword = (x, y)
                visited.add((x, y))

        return f"{manhattanDist(0, 0, x, y)} {manhattanDist(0, 0, *sword)}"


def main():
    start = time.perf_counter()

    s = Solution()
    print("--MAIN--")
    print(f"Result: {s.solve()}")

    print(f"\nTotal time: {time.perf_counter() - start: .4f} sec")


main()
