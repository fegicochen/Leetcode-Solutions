class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])

        cur = [0]
        best = [0]

        def dfs(i, j):
            if i < 0 or i >= n or j < 0 or j >=m or grid[i][j] == 0:
                return

            grid[i][j] = 0
            cur[0] += 1
            best[0] = max(best[0], cur[0])

            dfs(i+1, j)
            dfs(i-1, j)
            dfs(i, j+1)
            dfs(i, j-1)

        for row in range(n):
            for col in range(m):
                if grid[row][col] == 1:
                    dfs(row, col)
                    cur[0] = 0

        return best[0]
        # Time: O(n*m), Space:O(n*m)
                
                    
        
        