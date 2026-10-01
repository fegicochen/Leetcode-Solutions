class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        inputs = []
        n = len(matrix)
        for i in range(n):
            for j in range(n):
                inputs.append(matrix[i][j])
        
        count = 0
        for c in range(n-1, -1, -1):
            for r in range(n):
                matrix[r][c] = inputs[count]
                count += 1
        
        # Time: O(n^2), Space: O(n^2)
                



"""
0,0 -> 0,1
0,1 -> 1,1
1,0 -> 0,0
1,1 -> 1,0
"""