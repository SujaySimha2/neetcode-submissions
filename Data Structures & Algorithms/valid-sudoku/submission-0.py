class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i_c, i in enumerate(board):
            for j_c, j in enumerate(i):
                if j != ".":
                    for k in range(9):
                        if board[k][j_c] == j and k != i_c:
                            print(i_c, j_c, j, board[j_c][k])
                            print(k)
                            return False
                    for k in range(9):
                        if board[i_c][k] == j and k != j_c:
                            return False
                    s_c, s_r = 0, 0
                    match i_c:
                        case x if x < 3:
                            s_r = 0
                        case x if x >= 3 and x < 6:
                            s_r = 3
                        case x if x >= 6 and x < 9:
                            s_r = 6
                    match j_c:
                        case x if x < 3:
                            s_c = 0
                        case x if x >= 3 and x < 6:
                            s_c = 3
                        case x if x >= 6 and x < 9:
                            s_c = 6
                    for k in range(s_r, s_r+3):
                        for l in range(s_c, s_c+3):
                            if board[k][l] == j and k != i_c and l != j_c:
                                return False
        return True