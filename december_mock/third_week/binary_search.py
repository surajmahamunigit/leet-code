# 1.59

class Solution:
    def binary_search(self, nums: list[int], target: int) -> int:
        """Find a target number in given nums and return its index. If target not found return -1.

        Args:
            nums: integer array sorted in ascending order
            target: integer number to look within nums
        Returns:
            int: index of target number in nums
        Time complexity: O(log n) - n = len(nums)
        Space complexity: O(1)
        """

        # nums = [1,2,3,4,5,6,7,], target = 5

        left, right = 0, len(nums) - 1
        while left <= right:
            mid_index = (left + right) // 2

            if nums[mid_index] < target:
                left = mid_index + 1
            elif nums[mid_index] > target:
                right = mid_index - 1
            else:
                return mid_index
        return -1

s = Solution()

assert s.binary_search([1,2], 1) == 0
assert s.binary_search([1,2], 2) == 1
assert s.binary_search([1,2], 3) == -1
assert s.binary_search([1,2,3,4,], 5) == -1
assert s.binary_search([1,2,3,4,], 3) == 2
assert s.binary_search([-3,-2,3,4], -2) == 1
assert s.binary_search([-9,-7,-3,-1], -1) == 3
print("all tests passed")
