# 11.03

class Solution:
    def two_sum(self, nums: list[int], target: int) -> list[int]:
        """Find and return indices of two numbers that add up to the target.

            There will be exactly one solution.
        Args:
            nums: list of integers in ascending order
            target: target sum
        Returns:
            list[int]: 1-indexed positions of two numbers that add up to target
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(1)
        """

        # [1,2,3,4,7], target = 5

        left, right = 0, len(nums) - 1

        while left < right:
            curr_sum = nums[left] + nums[right]

            if curr_sum < target:
                left += 1
            elif curr_sum > target:
                right -= 1
            else:
                return [left+1, right+1]

s = Solution()

assert s.two_sum([1,1], 2) == [1,2]
assert s.two_sum([-1,1], 0) == [1,2]
assert s.two_sum([1,2,3,4], 5) == [1,4]
assert s.two_sum([1,3,5,7,9], 16) == [4,5]
print("all tests passed")