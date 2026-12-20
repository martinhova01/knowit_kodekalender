import time

import pandas as pd


class Solution:
    def __init__(self, test=False):
        self.test = test
        self.filename = "testinput.txt" if test else "input.txt"
        self.data = open(self.filename, encoding="utf-8").read().rstrip()

    def solve(self):

        arts = self.data.split("\n\n")

        df = pd.DataFrame()

        for art in arts:
            art = art.replace("\n", " ")
            fields = art.split(" ")
            d = {}
            for field in fields:
                key, value = field.split(":")
                d[key] = value
            df = pd.concat([df, pd.DataFrame([d])], ignore_index=True)

        df = df.dropna(subset=["navn", "art", "bed", "år"])

        complete = len(df)

        bed_num = pd.to_numeric(df["bed"], errors="coerce")
        aar_num = pd.to_numeric(df["år"], errors="coerce")

        gyldig_art = df["art"].isin(
            ["alrune", "diptam", "gjellegress", "tentakula", "bubotuber"]
        )

        gyldig_bed = (bed_num % 1 == 0) & (bed_num.between(1, 12))

        gyldig_aar = (aar_num % 1 == 0) & (aar_num.between(1000, 2026))

        gyldig_navn = df["navn"].notna() & (df["navn"].astype(str).str.len() >= 2)

        df = df[gyldig_art & gyldig_bed & gyldig_aar & gyldig_navn].reset_index(
            drop=True
        )

        print(complete, len(df))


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
