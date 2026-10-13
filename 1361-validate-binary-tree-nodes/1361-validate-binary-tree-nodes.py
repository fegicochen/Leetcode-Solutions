class Solution:
    def validateBinaryTreeNodes(self, n: int, leftChild: list[int], rightChild: list[int]) -> bool:
        left_set = set(leftChild)
        right_set = set(rightChild)

        root = -1

        for val in range(n):
            if val not in left_set and val not in right_set:
                root = val
                break

        if root == -1:
            return False

        visited = set()

        def dfs(node):
            if node in visited:
                return False

            visited.add(node)

            if leftChild[node] >= 0:
                if not dfs(leftChild[node]):
                    return False
            
            if rightChild[node] >= 0:
                if not dfs(rightChild[node]):
                    return False
            
            return True
        
        ans = dfs(root)

        if len(visited) != n:
            return False
            
        return ans


        
        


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
        