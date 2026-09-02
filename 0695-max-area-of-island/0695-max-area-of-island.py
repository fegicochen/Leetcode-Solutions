class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])

        best = 0
        def dfs(row, col):
            if row < 0 or row >= n or col < 0 or col >= m or grid[row][col] == 0:
                return 0

            grid[row][col] = 0

            return (1 + 
            dfs(row + 1, col) +
            dfs(row - 1, col) +
            dfs(row, col + 1) +
            dfs(row , col - 1))
        
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1:
                    area = dfs(i, j)
                    best = max(best, area)
        
        return best
        # Time: O(m * n), Space: O(1)