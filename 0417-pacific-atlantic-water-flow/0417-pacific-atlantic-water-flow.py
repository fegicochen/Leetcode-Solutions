class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pac, atl = set(), set()

        def dfs(r, c, visited, prevHeight):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS:
                return

            if (r,c) in visited:
                return

            if heights[r][c] < prevHeight:
                return

            visited.add((r,c))
            h = heights[r][c]

            dfs(r + 1, c, visited, h)
            dfs(r - 1, c, visited, h)
            dfs(r, c + 1, visited, h)
            dfs(r, c - 1, visited, h)

        for c in range(COLS):
            dfs(0, c, pac, -1)
            dfs(ROWS - 1, c, atl, -1)
        
        for r in range(ROWS):
            dfs(r, 0, pac, -1)
            dfs(r, COLS - 1, atl, -1)
        
        result = []

        for r, c in (pac & atl):
            result.append([r,c])
        
        return result
        # Time: O(m * n), Space: O(m * n)
