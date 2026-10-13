from collections import deque
class Solution:
    def wallsAndGates(self, rooms: list[list[int]]) -> None:
        """
        Do not return anything, modify rooms in-place instead.
        """
        q = deque()

        ROWS = len(rooms)
        COLS = len(rooms[0])
        INF = 2147483647

        for r in range(ROWS):
            for c in range(COLS):
                if rooms[r][c] == 0:
                    q.append((r,c))
        
        level = 0
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while q:
            n = len(q)
            for _ in range(n):
                r, c = q.popleft()

                for dr, dc in moves:
                    nr = r + dr
                    nc = c + dc
                    if 0 <= nr < ROWS and 0 <= nc < COLS and rooms[nr][nc] == INF:
                        rooms[nr][nc] = level + 1
                        q.append((nr, nc))

            level += 1
        
        # Time: O(m * n), Space: O(m * n)
            
"""
Input: rooms = 
[[I,-1,0,I],
[I,I,I,-1],
[I,-1,I,-1],
[0,-1,I,I]]

[[4,-1,0,1],
[3,2,1,-1],
[4,-1,2,-1],
[0,-1,3,4]]

Output: 
[[3,-1,0,1],
[2,2,1,-1],
[1,-1,2,-1],
[0,-1,3,4]]
"""

        