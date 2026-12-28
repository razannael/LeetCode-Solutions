import numpy as np

class Solution:
    def minLights(self, lights: list[int]) -> int:
        arr = np.asarray(lights, dtype=np.int32)
        n = arr.size
        if n == 0:
            return 0

        # 1. Vectorized difference array
        idx = np.flatnonzero(arr > 0)
        if idx.size == 0:
            return (n + 2) // 3

        v = arr[idx]
        left = np.maximum(0, idx - v)
        right = np.minimum(n - 1, idx + v) + 1

        diff = np.zeros(n + 1, dtype=np.int32)
        np.add.at(diff, left, 1)
        np.add.at(diff, right, -1)

        # 2. Vectorized prefix sum -> boolean mask of dark positions (with 0 sentinels)
        dark = np.zeros(n + 2, dtype=np.int8)
        dark[1:-1] = np.cumsum(diff[:-1]) == 0

        # 3. Find starts and ends of contiguous dark runs
        edges = np.diff(dark)
        starts = np.flatnonzero(edges == 1)
        ends = np.flatnonzero(edges == -1)

        gaps = ends - starts
        return int(np.sum((gaps + 2) // 3))       