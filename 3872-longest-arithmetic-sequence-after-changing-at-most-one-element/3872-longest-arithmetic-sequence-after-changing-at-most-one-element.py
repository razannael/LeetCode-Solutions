import numpy as np

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        a = np.asarray(nums, dtype=np.int64)

        # First-order discrete difference d[i] = a[i+1] - a[i], length m = n - 1
        d = np.diff(a)
        m = n - 1
        idx = np.arange(m, dtype=np.int64)

        # Second-order null-space mask: True where d[i-1] == d[i] (i.e. d2 == 0)
        fwd_same = np.empty(m, dtype=bool)
        fwd_same[0] = False
        fwd_same[1:] = d[:-1] == d[1:]

        fwd_reset = np.maximum.accumulate(np.where(~fwd_same, idx, 0))
        L_d = idx - fwd_reset + 1

        # If the entire difference array is constant, the whole array is arithmetic
        max_run = int(L_d.max())
        if max_run == m:
            return n

        bwd_same = np.empty(m, dtype=bool)
        bwd_same[-1] = False
        bwd_same[:-1] = d[:-1] == d[1:]

        rev_idx = idx[::-1]
        bwd_reset = np.minimum.accumulate(np.where(~bwd_same[::-1], rev_idx, m - 1))[::-1]
        R_d = bwd_reset - idx + 1

        # Baseline: extend any incomplete constant-difference run by 1 step (+2 elements)
        best = max_run + 2

        # Dipole conservation at interior nodes i = 1 .. n-2:
        # Replacing a[i] preserves d[i-1] + d[i] = 2 * s
        dipole_sum = d[:-1] + d[1:]
        even_mask = (dipole_sum & 1) == 0
        s = dipole_sum >> 1

        # Left run contribution from d[i-2] for i >= 2 (indices 1 .. m-2 in dipole_sum)
        left_ext = np.zeros(m - 1, dtype=np.int64)
        left_match = even_mask[1:] & (d[:-2] == s[1:])
        left_ext[1:] = np.where(left_match, L_d[:-2], 0)

        # Right run contribution from d[i+1] for i <= n-3 (indices 0 .. m-3 in dipole_sum)
        right_ext = np.zeros(m - 1, dtype=np.int64)
        right_match = even_mask[:-1] & (d[2:] == s[:-1])
        right_ext[:-1] = np.where(right_match, R_d[2:], 0)

        # Valid even dipoles bridge 2 steps in d plus matching flanking runs (+1 for elements)
        bridged_elements = np.where(even_mask, 3 + left_ext + right_ext, 0)

        return int(max(best, int(bridged_elements.max())))       