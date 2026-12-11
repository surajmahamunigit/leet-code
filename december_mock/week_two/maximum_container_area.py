# 12.35

class Solution:
    def max_area(self, height: list[int]) -> int:
        """Find the maximum container area.

        Args:
            height: integer array representing each lines index and height
        Returns:
            int: maximum container area
        Time complexity: O(n) - n = len(height)
        Space complexity: O(1)
        """

        # [1,4,2,6]
        max_area = 0
        left, right = 0, len(height) - 1

        while left < right:
            curr_area = (right - left) * min(height[left], height[right])
            max_area = max(max_area, curr_area)

            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1
        return max_area

s = Solution()

assert s.max_area([1,1]) == 1
assert s.max_area([2,1]) == 1
assert s.max_area([3,3,4,4]) == 9
print("all tests passed")