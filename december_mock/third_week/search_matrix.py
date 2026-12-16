# 2.14

class Solution:
    def search_matrix(self, matrix: list[list[int]], target: int) -> bool:
        """Search the m*n matrix for target number and return true if target exists.

        Args:
            matrix: given m*n matrix, with each row sorted in ascending order and first integer of each row is greater than last integer of previous row
            target: integer numer to look for
        Returns:
            bool: True if target number is found, else False
        Time complexity: O(m*n)
        Space complexity: O(1)
        """

        if not matrix or not matrix[0]:
            return False

        m = len(matrix)
        n = len(matrix[0])
        left = 0
        right = m * n - 1

        while left <= right:
            mid_index = (left + right) // 2
            row = mid_index // n
            col = mid_index % n

            if matrix[row][col] == target:
                return True

            if matrix[row][col] < target:
                left = mid_index + 1
            else:
                right = mid_index - 1

        return False

s = Solution()

assert s.search_matrix([[1,2,3],[4,6,8],[11,13,15]], 3) == True
assert s.search_matrix([[1,2,3],[4,6,8],[11,13,15]], 8) == True
assert s.search_matrix([[1,2,3],[4,6,8],[11,13,15]], 11) == True
assert s.search_matrix([[1,2], [5,6]], 4) == False
print("all tests passed")