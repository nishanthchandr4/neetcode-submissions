class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROW, COL = len(board), len(board[0])
        edgeO = set()

        def dfs(r, c):
            if min(r, c) < 0 or r == ROW or c == COL or board[r][c] == 'X' or (r, c) in edgeO:
                return
            edgeO.add((r, c))

            neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
            for dr, dc in neighbors:
                dfs(r + dr, c + dc)
            
        
        for r in range(ROW):
            if board[r][0] == 'O':
                 dfs(r, 0)
            if board[r][COL - 1] == 'O':
                 dfs(r, COL - 1)
        
        for c in range(COL):
            if board[0][c] == 'O':
                 dfs(0, c)
            if board[ROW - 1][c] == 'O':
                 dfs(ROW - 1, c)
        


        for r in range(ROW):
            for c in range(COL):
                if (r, c) in edgeO:
                    board[r][c] = 'O'
                else: 
                    board[r][c] = 'X'
        
        
        