class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

        N = 1 << n

        # Prerequisite bitmask for each node
        pre = [0] * n

        for u, v in edges:
            pre[v] |= (1 << u)

        dp = [-1] * N
        dp[0] = 0

        for mask in range(N):

            if dp[mask] == -1:
                continue

            # Current 1-based position
            pos = mask.bit_count() + 1

            for v in range(n):

                # Skip already processed nodes
                if mask & (1 << v):
                    continue

                # All prerequisites must be processed
                if (mask & pre[v]) != pre[v]:
                    continue

                new_mask = mask | (1 << v)

                profit = dp[mask] + score[v] * pos

                dp[new_mask] = max(dp[new_mask], profit)

        return dp[N - 1]