from collections import deque
class Solution:
    def wallsAndGates(self, rooms: list[list[int]]) -> None:
        """
        Do not return anything, modify rooms in-place instead.
        """
        q = deque()
        visited = set()

        ROWS = len(rooms)
        COLS = len(rooms[0])

        for r in range(ROWS):
            for c in range(COLS):
                if rooms[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))
        
        level = 0
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        while q:
            n = len(q)
            for i in range(n):
                row, col = q.popleft()
                rooms[row][col] = level
                for dr, dc in moves:
                    new_row = row + dr
                    new_col = col + dc
                    if 0 <= new_row < ROWS and 0 <= new_col < COLS and (new_row, new_col) not in visited and rooms[new_row][new_col] != -1:
                        q.append((new_row, new_col))
                        visited.add((new_row, new_col))
            level += 1
        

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

        