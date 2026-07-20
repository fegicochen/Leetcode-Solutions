class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])
        
        def shift_once(grid):
            shifted_grid = [[0] * n for _ in range(m)]

            for i in range(m):
                for j in range(n-1):
                    val = grid[i][j]
                    shifted_grid[i][j+1] = val
            
            for i in range(m - 1):
                val = grid[i][n-1]
                shifted_grid[i+1][0] = val
            
            val = grid[m-1][n-1]
            shifted_grid[0][0] = val

            return shifted_grid
        
        res = grid
        for i in range(k):
            res = shift_once(res)
        
        return res

        



"""
grid = [[1,2,3],[4,5,6],[7,8,9]], k = 1
[[1,2,3],[4,5,6],[7,8,9]]

[0][2] -> [1][0]
[1][2] -> [2][0]
"""

        