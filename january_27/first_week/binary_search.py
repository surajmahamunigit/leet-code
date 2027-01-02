# 8

class Solution:
    def binary_search(self, nums: list[int], target: int) -> int:
        """Find the target element in nums and return its index. If target is not in nums, return -1 instead.
        nums array is non-empty and doesn't contain any duplicates.
        Args:
            nums: list of integer sorted in ascending order
            target: integer to look for within nums
        Returns:
            int: index of target element in nums if found, else -1
        Time complexity: O(log n) - n = len(nums)
        Space complexity: O(1)
        """

        # Binary search problem

        # nums = [1,2,3,4], target = 4

        left, right = 0, len(nums) - 1
        while left <= right:
            mid_idx = (left + right) // 2

            if nums[mid_idx] < target:
                left = mid_idx + 1
            elif nums[mid_idx] > target:
                right = mid_idx - 1
            else:
                return mid_idx

        return - 1

s = Solution()

assert s.binary_search([1,2,3], 4) == -1
assert s.binary_search([1,2,3], 3) == 2
assert s.binary_search([1,2,3], 2) == 1
assert s.binary_search([1,2,3], 1) == 0
assert s.binary_search([1,2,3,5,7,10], 10) == 5
assert s.binary_search([1,2,3,5,7,10], -1) == -1
assert s.binary_search([1,2,3,5,7,10], 2) == 1
print("all tests passed")