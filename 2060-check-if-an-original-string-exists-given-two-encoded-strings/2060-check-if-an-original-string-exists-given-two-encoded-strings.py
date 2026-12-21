class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def parse_int(s: str, i: int) -> Iterator[tuple[int, int]]:
           
            n = 0
            j = i
            while j < len(s) and s[j].isdigit():
                n = n * 10 + int(s[j])
                j += 1
                yield n, j - i

        @functools.cache
        def dfs(i: int, j: int, skip: int) -> bool:
           
            if i == len(s1) and j == len(s2):
                return skip == 0
            if i < len(s1) and s1[i].isdigit():
                return any(dfs(i + k, j, skip - n) for n, k in parse_int(s1, i))
            elif j < len(s2) and s2[j].isdigit():
                return any(dfs(i, j + k, skip + n) for n, k in parse_int(s2, j))
            elif skip == 0 and i < len(s1) and j < len(s2):
                return s1[i] == s2[j] and dfs(i + 1, j + 1, skip)
            elif skip > 0 and i < len(s1):
                return dfs(i + 1, j, skip - 1)
            elif skip < 0 and j < len(s2):
                return dfs(i, j + 1, skip + 1)
            return False
            
        return dfs(0, 0, 0)