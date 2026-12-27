class Solution:
    def trafficSignal(self, timer):
        dp = [None] * 1001

        dp[0] = "Green"
        dp[1] = "Invalid"
        dp[30] = "Orange"
        dp[31] = "Red"
        dp[91] = "Invalid"

        for c in range(1, timer + 1):
            if dp[c] is not None: continue
            # Groundbreaking transition
            dp[c] = dp[c - 1]
        return dp[timer]