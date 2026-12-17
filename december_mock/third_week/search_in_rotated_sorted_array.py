# 10.37

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        """Find and return index of target number, otherwise return -1.

        Args:
            nums: integer array sorted in ascending order and left rotated
            target: number to look within nums
        Returns:
            int: index of target number if found, else return - 1
        Time complexity: O(log n) - n = len(nums)
        Space complexity: O(1)
        """

        # nums = [3,4,5,1,2], target = 2

        if len(nums) == 0:
            return -1

        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1

s = Solution()

assert s.search([], 2) == -1
assert s.search([1], 1) == 0
assert s.search([1], 2) == -1
assert s.search([2,1], 1) == 1
assert s.search([2,3,1], 3) == 1
assert s.search([2,3,1], 2) == 0
assert s.search([-3,-2,-1,-4], -4) == 3
print("all tests passed")