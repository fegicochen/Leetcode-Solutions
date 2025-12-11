class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        columns = len(board[0])


        def isRowValid(r):
            seen = set()
            for c in range(columns):
                v = board[r][c]
                if v != ".":
                    if v in seen:
                        return False
                    seen.add(v)
            return True

        def isColumnValid(c):
            seen = set()
            for r in range(rows):
                v = board[r][c]
                if v != ".":
                    if v in seen:
                        return False
                    seen.add(v)
            return True
        
        def isGridValid(r,c):
            seen = set()
            for i in range(r, r + 3):
                for j in range(c, c + 3):
                    v = board[i][j]
                    if v != ".":
                        if v in seen:
                            return False
                        seen.add(v)
            return True

        for i in range(rows):
            if not isRowValid(i):
                return False
        
        for j in range(columns):
            if not isColumnValid(j):
                return False
        
        for i in range(0, 7, 3):
            for j in range(0, 7, 3):
                if not isGridValid(i,j):
                    return False
        
        return True
        

                



        
        