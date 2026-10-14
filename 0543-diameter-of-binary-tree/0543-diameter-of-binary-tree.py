# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_d = 0
        
        def dfs(node):
            nonlocal max_d
            if not node:
                return 0

            left, right = 0, 0

            if node.left:
                left = 1 + dfs(node.left)
                
            if node.right:
                right = 1 + dfs(node.right)

            max_d = max(max_d, left + right)
            return max(left, right)
        
        dfs(root)
        return max_d
 

"""

        1
       /
      2   
     / \  
    4   5
   /     \
  3       6
"""