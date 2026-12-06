class Solution:
    def str2tree(self, s: str) -> Optional[TreeNode]:
        i, cur, stack = 0, None, []
        while i < len(s):
            if s[i] == '(':
                i += 1
            elif s[i] == ')':
                cur = stack.pop()
                i += 1
            else:
                n = ''
                while i < len(s) and (s[i].isdigit() or s[i] == '-'):
                    n += s[i]
                    i += 1
                node = TreeNode(int(n))
                if cur:
                    stack.append(cur)
                    if not cur.left:
                        cur.left = node
                    else:
                        cur.right = node
                cur = node
        return cur