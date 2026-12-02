class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        table = []
        squareMap = {}

        for row in range(len(board)):
            rowMap = {}
            colMap = {}
            for col in range(len(board)):
                elem = board[row][col]

                if elem == ".":
                    pass
                elif elem not in rowMap:
                    rowMap[elem] = 1
                else:
                    return False

                elemCol = board[col][row]
                if elemCol == ".":
                    pass
                elif elemCol not in colMap:
                    colMap[elemCol] = 1
                else:
                    return False

                key = (row//3, col//3)
                if key not in squareMap:
                    squareMap[key] = {}

                if elem == ".":
                    pass
                elif elem not in squareMap[key]:
                    squareMap[key][elem] = 1
                else:
                    return False

        return True
