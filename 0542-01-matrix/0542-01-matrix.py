from collections import deque
class Solution:
    def updateMatrix(self, mat: List[List[int]]) -> List[List[int]]:
        queue = deque()

        ROWS = len(mat)
        COLS = len(mat[0])
        visited = set()

        for r in range(ROWS):
            for c in range(COLS):
                if mat[r][c] == 0:
                    queue.append((r,c))
                    visited.add((r,c))


        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                
                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visited:
                        visited.add((nr, nc))
                        mat[nr][nc] = mat[r][c] + 1
                        queue.append((nr,nc))
        return mat

        # Time: O(m*n), Space: O(m*n)
