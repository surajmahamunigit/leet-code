# 2.19

class Solution:
    def min_in_rsa(self, nums: list[int]) -> int:
        """Find the minimum number in the given rotated sorted array.
            All values are unique.
        Args:
            nums: list of integers sorted and rotated
        Returns:
            int: smallest number in the given rotated sorted array
        Time complexity: O(log n) - n = len(nums)
        Space complexity: O(1)
        """

        # nums = [3,4,1,2]
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2

            if nums[mid] >= nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]

s = Solution()

assert s.min_in_rsa([1,2,3,4,5]) == 1
assert s.min_in_rsa([3,4,5,1,2]) == 1
assert s.min_in_rsa([3,1,2]) == 1
assert s.min_in_rsa([-4,-3,-2,-1]) == -4
print("all tests passed")