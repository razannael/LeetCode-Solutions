class Solution:
    def findClosestLeaf(self, root: Optional[TreeNode], k: int) -> int:
        from collections import defaultdict, deque
        
        # Build graph (undirected)
        graph = defaultdict(list)
        target = None

        def dfs(node, parent):
            nonlocal target
            if not node:
                return
            
            if node.val == k:
                target = node
            
            if parent:
                graph[node].append(parent)
                graph[parent].append(node)
            
            dfs(node.left, node)
            dfs(node.right, node)

        dfs(root, None)

        # BFS from target node
        q = deque([target])
        seen = {target}

        while q:
            node = q.popleft()

            # If this node is a leaf in the tree
            if not node.left and not node.right:
                return node.val

            for nei in graph[node]:
                if nei not in seen:
                    seen.add(nei)
                    q.append(nei)