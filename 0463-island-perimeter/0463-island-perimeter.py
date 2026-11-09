class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        perimeter = 0
        found = False

        visited = set()

        def dfs(r, c):
            nonlocal perimeter
            if (r,c) in visited:
                return

            if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                perimeter += 1
                return

            if grid[r][c] != 1:
                perimeter += 1
                return
            
            visited.add((r,c))

            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
            return

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    dfs(r,c)
                    found = True
                    break
            if found == True:
                break
        
        return perimeter