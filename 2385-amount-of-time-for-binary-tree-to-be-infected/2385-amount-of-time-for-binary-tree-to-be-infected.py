from collections import defaultdict, deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def amountOfTime(self, root: TreeNode | None, start: int) -> int:
        if not root:
            return 0
        
        graph = defaultdict(list)

        def dfs(node):
            if not node:
                return

            if node.left:
                graph[node.val].append(node.left.val)
                graph[node.left.val].append(node.val)
                dfs(node.left)

            if node.right:
                graph[node.val].append(node.right.val)
                graph[node.right.val].append(node.val)
                dfs(node.right)
            
            return
        
        dfs(root)

        q = deque([start])
        visited = set()
        visited.add(start)

        mins = -1

        while q:
            for _ in range(len(q)):
                val = q.popleft()
                for nei in graph[val]:
                    if nei not in visited:
                        q.append(nei)
                        visited.add(nei)
            mins += 1
        
        return mins



"""
     1
    / \
   5   3 <- infected
      / \
     10  6
"""
        