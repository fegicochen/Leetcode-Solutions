class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        for i in range(n):
            matrix[i].reverse()
        
        # Time: O(n^2), Space: O(1)
                



"""
0,0 -> 0,1
0,1 -> 1,1
1,0 -> 0,0
1,1 -> 1,0
"""