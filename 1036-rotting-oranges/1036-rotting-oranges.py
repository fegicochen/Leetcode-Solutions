class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        rows = len(grid)
        cols = len(grid[0])
        mins = 0
        num_fresh = 0
        q = deque()

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    num_fresh += 1
                if grid[i][j] == 2:
                    q.append((i,j))

        if num_fresh == 0:
            return 0
        
        while q:
            size = len(q)
            mins += 1
            for i in range(size):
                r, c = q.popleft()
                check = [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]
                for dr, dc in check:
                    if 0 <= dr < rows and 0 <= dc < cols and grid[dr][dc] == 1:
                        grid[dr][dc] = 2
                        num_fresh -= 1
                        if num_fresh == 0:
                            return mins
                        q.append((dr,dc))

        return -1

        # Time: O(m*n), Space: O(m*n)



        
        