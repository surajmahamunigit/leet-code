
# 10.41

class Solution:
    def max_water(self, height: list[int]) -> int:
        """Find the container area that can contain most water.
        heights array is non-empty and its minimum length is 2.

        Args:
            height: integer array representing height of each line at ith index.
        Returns:
            int: container area that can contain most water
        Time complexity: O(n) - n = len(height)
        Space complexity: O(1)
        """

        # height = [1,2,5,3]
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

assert s.max_water([1,2]) == 1
assert s.max_water([2,1]) == 1
assert s.max_water([1,2,3]) == 2
assert s.max_water([3,2,1]) == 2
assert s.max_water([3,2,2,1]) == 4
assert s.max_water([1,8,6,2,5,4,8,3,7]) == 49
print("all tests passed")