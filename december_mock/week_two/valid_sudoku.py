# 10.37

from collections import defaultdict

class Solution:
    def valid_sudoku(self, board: list[list[str]]) -> bool:
        """Find out if the given 9*9 sudoku board is valid or not.
        Args:
            board: given 9*9 sudoku board
        Returns:
            bool: True if the board is valid, else False
        Time complexity: O(1) - 9*9 board
        Space complexity: O(1) - 9*9 board
        """

        rows = defaultdict(set)
        columns = defaultdict(set)
        squares = defaultdict(set)
        for row in range(9):
            for col in range(9):
                item = board[row][col]

                if item == ".":
                    continue

                if item in rows[row] or item in columns[col] or item in squares[(row//3, col//3)]:
                    return False

                rows[row].add(item)
                columns[col].add(item)
                squares[(row//3, col//3)].add(item)

        return True

s = Solution()

empty = [["."] * 9 for _ in range(9)]
assert s.valid_sudoku(empty) == True

board = [["."] * 9 for _ in range(9)]
board[0][0] = board[0][8] = "5"
assert s.valid_sudoku(board) == False

board = [["."] * 9 for _ in range(9)]
board[0][8] = board [8][8] = "6"
assert s.valid_sudoku(board) == False

board = [["."] * 9 for _ in range(9)]
board[2][1] = board[1][2] = "7"
assert s.valid_sudoku(board) == False

print("all tests passed")