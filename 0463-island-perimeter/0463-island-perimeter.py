class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        perimeter = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    perimeter += 4
                    # above it
                    if r - 1 >= 0 and grid[r-1][c] == 1:
                        perimeter -= 2
                        
                    # left of it
                    if c - 1 >= 0 and grid[r][c-1] == 1:
                        perimeter -= 2
        
        return perimeter