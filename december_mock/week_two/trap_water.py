# 7.54

class Solution:
    def trap_water(self, height: list[int]) -> int:
        """Find out how much water is trapped between bars.

        Args:
            height: integer array representing each bars height and width is 1
        Returns:
             int: total water trapped between the bars
        Time complexity: O(n) - n = len(height)
        Space complexity: O(1)
        """

        # [1,2,3,0,3,2]

        water_trapped = 0
        left, right = 0, len(height)  - 1
        left_max, right_max = height[left], height[right]

        while left < right:

            if height[left] <= height[right]:
                left_max = max(left_max, height[left])
                water_trapped += left_max - height[left]
                left += 1
            else:
                right_max = max(right_max, height[right])
                water_trapped += right_max - height[right]
                right -= 1
        return water_trapped

s = Solution()

assert s.trap_water([1,0]) == 0
assert s.trap_water([0,1]) == 0
assert s.trap_water([1,2,1]) == 0
assert s.trap_water([1,0,1]) == 1
assert s.trap_water([2,1,0]) == 0
assert s.trap_water([1,2,3]) == 0
assert s.trap_water([2,1,0,1]) == 1
assert s.trap_water([2,0,0,1]) == 2
print("all tests passed")