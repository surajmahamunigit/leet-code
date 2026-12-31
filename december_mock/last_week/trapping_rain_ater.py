# 10.57

class Solution:
    def trapped_water(self, height: list[int]) -> int:
        """Find the trapped water between the bars.
        height is non-empty integer array and minimum length of array is 2. Each bar has fixed width of 1.
        Args:
            height: list of integer representing height of each bar
        Returns:
            int: total water trapped between the bars
        Time complexity: O(n) - n = len(height)
        Space complexity: O(1)
        """

        # height = [1,3,5,2,7]

        # Two pointers approach
        water_trapped = 0
        left, right = 0, len(height) - 1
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

assert s.trapped_water([0,0,0]) == 0
assert s.trapped_water([1,2]) == 0
assert s.trapped_water([2,1]) == 0
assert s.trapped_water([1,0,2]) == 1
assert s.trapped_water([2,0,1]) == 1
assert s.trapped_water([1,3,2]) == 0
assert s.trapped_water([1,2,3]) == 0
assert s.trapped_water([2,1,4,2,0,1]) == 2
print("all tests passed")