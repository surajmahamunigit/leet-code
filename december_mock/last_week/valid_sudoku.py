## 2.07

from collections import defaultdict

class Solution:
    def valid_sudoku(self, board: list[list[str]]) -> bool:
        """Find out if the given 9*9 board is valid or not.

        Args:
            board: given 9*9 board
        Returns:
            bool: True if board is valid, else False.
        Time complexity: O(1) - 9*9 board
        Space complexity: O(1)
        """

        rows = defaultdict(set)
        columns = defaultdict(set)
        squares = defaultdict(set)
        for row in range(9):
            for col in range(9):
                char = board[row][col]

                if char == ".":
                    continue

                if char in rows[row] or char in columns[col] or char in squares[(row//3,col//3)]:
                    return False

                rows[row].add(char)
                columns[col].add(char)
                squares[(row//3, col//3)].add(char)
        return True

s = Solution()

def empty():
    return [["."] * 9 for _ in range(9)]

assert s.valid_sudoku(empty()) is True

b = empty()
b[0][0] = 5
b[0][8] = 5
assert s.valid_sudoku(b) is False

c = empty()
c[0][1] = 2
c[1][1] = 2
assert s.valid_sudoku(c) is False

d = empty()
d[0][1] = 10
d[8][8] = 10
assert s.valid_sudoku(d) is True

print("all tests passed")