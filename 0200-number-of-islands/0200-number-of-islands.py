from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row = len(grid)
        col = len(grid[0])
        count = 0

        def bfs(r, c):
            queue = deque([(r, c)])
            grid[r][c] = '0'

            while queue:
                curr_r, curr_c = queue.popleft()

                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nr, nc = curr_r + dr, curr_c + dc
                    if nr >= 0 and nr < row and nc >= 0 and nc < col and grid[nr][nc] == '1':
                        queue.append((nr, nc))
                        grid[nr][nc] = '0'

        for i in range(row):
            for j in range(col):
                if grid[i][j] == '1':
                    count += 1
                    bfs(i,j)
        
        return count
        # Time: O(m * n), Space: O(min(n, m))

        
