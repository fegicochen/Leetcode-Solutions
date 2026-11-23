from collections import deque
class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        def num_to_coords(num):
            i = num - 1
            rows_from_bottom = i // n
            # find row
            row = n - 1 - rows_from_bottom
            # find col
            col = i % n
            if rows_from_bottom % 2 == 1:
                col = n - 1 - col
            
            return (row, col)
        
        q = deque([1])
        visited = set()
        visited.add(1)
        steps = -1
        while q:
            level = len(q)
            steps += 1
            for _ in range(level):
                node = q.popleft()

                if node == n*n:
                    return steps

                for i in range(node + 1, min(n*n, node + 6) + 1):
                    row, col = num_to_coords(i)
                    dest = board[row][col] if board[row][col] != -1 else i
                    if dest not in visited:
                        q.append(dest)
                        visited.add(dest)
            
        return -1
        # Time: O(n^2), Space: O(n^2)
"""
[[-1,-1],
 [-1,3]]

 43
 12

 q = [2,3,4]
 level = 3
 2
"""



"""
to find row, divide
num = 6
i = num - 1
i / n -> 5 / 6 = 0

row = n - 1 - 0

to find col, mod, but if row from bottom is odd flip
num - 1 % n

10 = 4
n - 1 - 4 = 6 - 5 = 1

11 = 5
n - 1 - 5 = 0

"""
        