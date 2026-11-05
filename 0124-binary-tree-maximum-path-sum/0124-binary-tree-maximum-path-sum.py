# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        max_path = float('-inf')

        def dfs(node):
            nonlocal max_path
            if not node:
                return 0
            
            left_ans = dfs(node.left)
            right_ans = dfs(node.right)

            max_so_far = node.val

            if left_ans > 0:
                max_so_far += left_ans
            
            if right_ans > 0:
                max_so_far += right_ans

            max_path = max(max_path, max_so_far)

            return node.val + (max(left_ans, right_ans) if left_ans > 0 or right_ans > 0 else 0)
        
        dfs(root)
        
        return max_path
        