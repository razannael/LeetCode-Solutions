class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        clean = joker = 0

        for ch in t:
            if joker < n and s[joker] == ch:
                joker += 1
            joker = max(joker, clean + 1)

            if clean < n and s[clean] == ch:
                clean += 1

        return joker >= n