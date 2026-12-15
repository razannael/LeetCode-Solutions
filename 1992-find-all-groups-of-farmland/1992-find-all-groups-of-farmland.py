class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        cols = list(zip(*land, repeat(0)))
        rows = zip(*cols, repeat(0))
        return [
            [r, c, col.index(0, r) - 1, row.index(0, c) - 1]
            for r, row in enumerate(rows)
            for c, col in enumerate(cols)
            if row[c-1] < row[c] > col[r-1]
        ]