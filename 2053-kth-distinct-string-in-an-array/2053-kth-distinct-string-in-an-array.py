from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        counts = Counter(arr)
        distincts = [s for s in arr if counts[s] == 1]
        return distincts[k - 1] if len(distincts) >= k else ""         