class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            hashset = set()
            for num in row:
                if num != "." and num in hashset:
                    return False
                hashset.add(num)
        
        for col in range(len(board)):
            hashset = set()
            for row in range(len(board[0])):
                if board[row][col] != "." and board[row][col] in hashset:
                    return False
                hashset.add(board[row][col])
        
        for i in range(0, len(board), 3):
            for j in range(0, len(board), 3):
                hashset = set()
                for x in range(i, i + 3):
                    for y in range(j, j + 3):
                        if board[x][y] != "." and board[x][y] in hashset:
                            return False
                        hashset.add(board[x][y])

        return True
        