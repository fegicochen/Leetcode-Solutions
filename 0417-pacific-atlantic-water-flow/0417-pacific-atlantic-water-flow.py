class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pac, atl = [], []

        def dfs(r, c, visit, prevHeight):
            if (r,c) in visit or r < 0 or r >= ROWS or c < 0 or c >= COLS:
                return

            height = heights[r][c]
            
            if height >= prevHeight:
                visit.append((r,c))
            else:
                return

            dfs(r + 1, c, visit, height)
            dfs(r - 1, c, visit, height)
            dfs(r, c + 1, visit, height)
            dfs(r, c - 1, visit, height)


        for c in range(COLS):
            dfs(0, c, pac, heights[0][c])
            dfs(ROWS - 1, c, atl, heights[ROWS - 1][c])
        
        for r in range(ROWS):
            dfs(r, 0, pac, heights[r][0])
            dfs(r, COLS - 1, atl, heights[r][COLS - 1])
        
        result = []

        for coord in pac:
            if coord in atl:
                result.append(coord)
        
        return result



