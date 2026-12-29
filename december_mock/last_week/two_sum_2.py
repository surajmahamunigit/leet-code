# 8.23

class Solution:
    def two_sum(self, nums: list[int], target: int) -> list[int]:
        """Return the index of two elements of nums that add up to target.
        integer array is sorted in ascending order.
        Args:
            nums: given list of integers
            target: addition of two numbers
        Returns:
            list[int]: 1-indexes of two numbers that add up to target
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(1)
        """

        # nums=[1,2,3,4,], target=5

        left, right = 0, len(nums) - 1

        while left < right:
            curr_sum = nums[left] + nums[right]

            if curr_sum == target:
                return [left + 1, right + 1]

            if curr_sum < target :
                left += 1
            else:
                right -= 1
        return []

s = Solution()

assert s.two_sum([3,4,5], 6) == []
assert s.two_sum([3,4,5], 7) == [1, 2]
assert s.two_sum([3,4,5], 9) == [2, 3]
assert s.two_sum([3,4,5], 8) == [1, 3]
assert s.two_sum([-3,-2,4,5], -5) == [1, 2]
print("all tests passed")