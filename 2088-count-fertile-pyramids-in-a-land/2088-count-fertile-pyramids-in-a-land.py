import numpy as np

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        if n < 3 or m < 2:
            return 0

        if n < 40:
            def solve(g):
                prev = [0] * (n + 2)
                ans = 0
                for row in reversed(g):
                    cur = [x and k + 1 for x, k in zip(row, map(min, prev, prev[1:], prev[2:]))]
                    ans += sum(cur) - sum(row)
                    prev = [0] + cur + [0]
                return ans
            return solve(grid) + solve(grid[::-1])

        a = np.array(grid, dtype=np.int32)
        s = np.stack((a[::-1], a), axis=1)
        total = int(a.sum()) * 2
        prev = np.zeros((2, n + 2), dtype=np.int32)
        acc = 0
        for i in range(m):
            row = s[i]
            k = np.minimum(np.minimum(prev[:, :-2], prev[:, 1:-1]), prev[:, 2:])
            k += 1
            k *= row
            acc += int(k.sum())
            prev[:, 1:-1] = k
        return acc - total