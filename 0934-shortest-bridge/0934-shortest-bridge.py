from collections import deque
class Solution:
    def shortestBridge(self, grid: list[list[int]]) -> int:
        N = len(grid)
        queue = deque()

        def dfs(r, c):
            if r < 0 or r >= N or c < 0 or c >= N or grid[r][c] == 0 or grid[r][c] == 2:
                return

            if grid[r][c] == 1:
                grid[r][c] = 2
                queue.append((r,c))

            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)

        found = False
        for r in range(N):
            for c in range(N):
                if grid[r][c] == 1:
                    dfs(r, c)
                    found = True
                    break
            if found:
                break
        
        steps = 0
        directions = ((-1,0), (1,0), (0,1), (0,-1))
        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
            
                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if nr < 0 or nr >= N or nc < 0 or nc >= N:
                        continue

                    if grid[nr][nc] == 1:
                        return steps

                    if grid[nr][nc] == 0:
                        grid[nr][nc] = 2
                        queue.append((nr, nc))
            steps += 1
        
        return -1


"""
Input: grid = 
[[1,1,1,1,1],
 [1,0,0,0,1],
 [1,0,2,0,1],
 [1,0,0,0,1],
 [1,1,1,1,1]]
Output: 1

go and mark one island with 2's. then one will be 1's one will be 2's

bfs off of all nodes of one island and when u make it to second island, return steps taken
mark as visited along traversing

time: O(N^2), space: O(N^2)
"""
        