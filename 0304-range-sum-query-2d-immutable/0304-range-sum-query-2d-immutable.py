class NumMatrix:
    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix

        m = len(matrix)
        n = len(matrix[0])
        matrix_sum = [[0] * n for _ in range(m)]

        for r in range(m):
            for c in range(n):
                left, above, overlap = 0, 0, 0
                if c > 0:
                    left = matrix_sum[r][c-1]
                
                if r > 0:
                    above = matrix_sum[r - 1][c]
                
                if r > 0 and c > 0:
                    overlap = matrix_sum[r-1][c-1]

                matrix_sum[r][c] = matrix[r][c] + left + above - overlap

        self.matrix_sum = matrix_sum
        print(matrix_sum)
        
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        left, above, overlap = 0, 0, 0
        if row1 > 0 and col1 > 0:
            overlap = self.matrix_sum[row1-1][col1-1]
            print('overlap = ', overlap)
        
        if col1 > 0:
            left = self.matrix_sum[row2][col1-1]
            print('left = ', left)
        
        if row1 > 0:
            above = self.matrix_sum[row1-1][col2]
            print('above = ', above)
        
        return self.matrix_sum[row2][col2] - left - above + overlap
        
"""
[3,3, 4, 8, 10]
[8,14,18,24,27]
[9,17,21]
[13]
[14]
29-9-4-8=8
"""
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)