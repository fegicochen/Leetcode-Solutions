# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(node, m):
            if not node:
                return 0
            
            left = dfs(node.left, max(m, node.val))
            right = dfs(node.right, max(m, node.val))

            if node.val < m:
                return left + right
            else:
                return left + right + 1
        
        return dfs(root, root.val)
        
        # Time: O(n), Space: O(h)