class Solution:
    def depthSumInverse(self, nestedList: List[NestedInteger]) -> int:
        level_sum = {}
        maxDepth = 1

        def dfs(nlist, depth):
            nonlocal maxDepth
            maxDepth = max(maxDepth, depth)

            for item in nlist:
                if item.isInteger():
                    level_sum[depth] = level_sum.get(depth, 0) + item.getInteger()
                else:
                    dfs(item.getList(), depth + 1)

        dfs(nestedList, 1)

        ans = 0
        for depth, s in level_sum.items():
            ans += s * (maxDepth - depth + 1)

        return ans