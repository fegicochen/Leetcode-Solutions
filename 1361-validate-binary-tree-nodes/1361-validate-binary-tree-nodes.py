class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: list[int], rightChild: list[int]) -> bool:
        in_degree = [0] * n
        for i in range(n):
            left = leftChild[i]
            right = rightChild[i]

            if left >= 0:
                in_degree[left] += 1
                if in_degree[left] > 1: return False

            if right >= 0:
                in_degree[right] += 1
                if in_degree[right] > 1: return False
        
        root = -1
        for idx, deg in enumerate(in_degree):
            if deg == 0:
                if root != -1:
                    return False
                root = idx
                
        
        if root == -1:
            return False
        
        visited = set()
        def dfs(node):
            if node == -1:
                return
            
            visited.add(node)

            left = leftChild[node]
            right = rightChild[node]

            if left not in visited:
                dfs(left)
            
            if right not in visited:
                dfs(right)
        
        dfs(root)

        return len(visited) == n


        
        


"""
     0
  1     2
       3  

binary tree if:
    - all nodes connected
    - no cycles
    - there is one root
    - in degree max 1 (1 parent)
"""
        