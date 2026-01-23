class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        visited = set()
        ROWS, COLS = len(board), len(board[0])

        def dfs(i, j):
            if i < 0 or i >= ROWS or j < 0 or j >= COLS or (i, j) in visited or board[i][j] == 'X':
                return
            
            visited.add((i,j))

            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        for j in range(COLS):
            if board[0][j] == 'O':
                dfs(0, j)
            if board[ROWS - 1][j] == 'O':
                dfs(ROWS - 1, j)
        
        for i in range(ROWS):
            if board[i][0] == 'O':
                dfs(i, 0)
            if board[i][COLS - 1] == 'O':
                dfs(i, COLS - 1)
        
        for i in range(1, ROWS - 1):
            for j in range(1, COLS - 1):
                if board[i][j] == 'O' and (i, j) not in visited:
                    board[i][j] = 'X'
        # Time: O(m * n), Space: O(m * n)
