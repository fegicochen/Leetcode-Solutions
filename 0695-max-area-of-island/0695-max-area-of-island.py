class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])

        best = 0
        visited = set()
        def dfs(row, col):
            if row < 0 or row >= n or col < 0 or col >= m or (row, col) in visited or grid[row][col] == 0:
                return 0

            visited.add((row,col))

            return (1 + 
            dfs(row + 1, col) +
            dfs(row - 1, col) +
            dfs(row, col + 1) +
            dfs(row , col - 1))
        
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1 and (i, j) not in visited:
                    area = dfs(i, j)
                    best = max(best, area)
        
        return best   