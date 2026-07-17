class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m = len(matrix)
        n = len(matrix[0])
        i = 0
        j = 0
        visited = set()
        res = []
        visited.add((0,0))
        res.append(matrix[0][0])
        while len(visited) < (m * n):
            while j + 1 < n and (i, j + 1) not in visited:
                j += 1
                res.append(matrix[i][j])
                visited.add((i,j))
            while i + 1 < m and (i + 1,j) not in visited:
                i += 1
                res.append(matrix[i][j])
                visited.add((i,j))

            while j - 1 >= 0 and (i,j - 1) not in visited:
                j -= 1
                res.append(matrix[i][j])
                visited.add((i,j))

            while i - 1 >= 0 and (i - 1,j) not in visited:
                i -= 1
                res.append(matrix[i][j])
                visited.add((i,j))           
        
        return res
        # Time: O(m * n), Space: O(m * n)

"""
matrix = 
[[1,2,3],
 [4,5,6],
 [7,8,9]]
 (0,0), (0,1), (0,2), (1,2), (2,2), (2,1), (2,0), (1,0), (1,1)
"""
        