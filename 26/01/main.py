from collections import Counter, defaultdict
import time


houses = {
    "Griffing": ["modig", "dristig", "ridderlig"],
    "Håsblås": ["lojal", "tålmodig", "rettferdig"],
    "Ravnklo": ["klok", "vittig", "lærevillig"],
    "Smygard": ["ambisiøs", "listig", "stolt"],
}


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().strip()

    def solve(self):

        res = defaultdict(int)

        for line in self.data.split("\n"):
            split = line.split(": ")
            wish = None
            if len(split) == 2:
                _, traits = split
                traits = traits.split(", ")
            else:
                _, traits, wish = split
                traits = traits.split(", ")
                tmp = []
                for trait in traits:
                    trait = trait.split(" ")[0]
                    tmp.append(trait)
                traits = tmp
                wish = wish[:-1]

            house_matches = defaultdict(int)
            for trait in traits:
                for house, house_traits in houses.items():
                    if trait in house_traits:
                        house_matches[house] += 1

            c = Counter(house_matches)
            best = max(c.values())
            top = [h for h, n in c.items() if n == best]

            if len(top) == 1:
                res[top[0]] += 1
            elif wish in top:
                res[wish] += 1
            else:
                res["HATTESTOP"] += 1

        return f"{res['Griffing']} {res['Håsblås']} {res['Ravnklo']} {res['Smygard']} {res['HATTESTOP']}"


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
