def isValidSudoku(board):
    for i in range(9):
        row = {}
        col = {}
        block = {}
        row_start = 3 * (i // 3)
        col_start = 3 * (i % 3)
        
        for j in range(9):
          
            if board[i][j] != '.' and board[i][j] in row:
                return False
            row[board[i][j]] = 1
       
            if board[j][i] != '.' and board[j][i] in col:
                return False
            col[board[j][i]] = 1
            
          
            r = row_start + j // 3
            c = col_start + j % 3
            if board[r][c] != '.' and board[r][c] in block:
                return False
            block[board[r][c]] = 1
            
    return True

board = [
    ["5","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]
]

print(isValidSudoku(board))  
