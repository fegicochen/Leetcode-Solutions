# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def createBinaryTree(self, descriptions: List[List[int]]) -> Optional[TreeNode]:
        node_map = {}
        children = set()
        for p, c, l in descriptions:
            children.add(c)
            if p in node_map:
                continue
            node = TreeNode(p)
            node_map[p] = node
            
        
        for p, c, l in descriptions:
            node = node_map[p]
            if c in node_map:
                child = node_map[c]
            else:
                child = TreeNode(c)
            if l:
                node.left = child
            else:
                node.right = child

        for node_val in node_map:
            if node_val not in children:
                return node_map[node_val]
        # Time: O(n), Space: O(n)