class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res = []
        col = set()
        positiveDiag = set()
        negativeDiag = set()

        board = [["."] * n for i in range(n)]

        def backtrack(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return

            for c in range(n):
                if c in col or (r + c) in positiveDiag or (r - c) in negativeDiag:
                    continue
                
                col.add(c)
                positiveDiag.add(r + c)
                negativeDiag.add(r - c)
                board[r][c] = "Q"

                backtrack(r + 1)

                col.remove(c)
                positiveDiag.remove(r + c)
                negativeDiag.remove(r - c)
                board[r][c] = "."

        backtrack(0)
        return res
