# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        g = defaultdict(list)

        def dfs(node):
            if not node:
                return
            if node.left:
                g[node.val].append(node.left.val)
                g[node.left.val].append(node.val)
                dfs(node.left)
            if node.right:
                g[node.val].append(node.right.val)
                g[node.right.val].append(node.val)
                dfs(node.right)

        dfs(root)

        q = deque([target.val])
        seen = set([target.val])

        while q and k > 0:
            size = len(q)
            for _ in range(size):
                val = q.popleft()
                for nei in g[val]:
                    if nei not in seen:
                        q.append(nei)
                        seen.add(nei)
            k -= 1

        return list(q)
        # Time: O(n), Space: O(n)
        