"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        q = deque([node])
        clone = {node: Node(node.val)}

        while q:
            cur = q.popleft()
            for n in cur.neighbors:
                if n not in clone:
                    q.append(n)
                    clone[n] = Node(n.val)
                clone[cur].neighbors.append(clone[n])

        return clone[node]

        # Time: O(n^2), Space: O(n)





        