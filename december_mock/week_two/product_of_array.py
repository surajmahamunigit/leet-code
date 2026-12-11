# 9.31

class Solution:
    def product_of_array(self, nums: list[int]) -> list[int]:
        """Return, for each index, the product of all other element sin nums.

        Args:
            nums: list of integers
        Returns:
            list[int]: product of given integer array
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(n)
        """

        # [1,2,3,4,4]

        # prefix numbers product
        pre = 1
        result = [1] * len(nums)
        for index in range(len(nums)):
            result[index] = pre
            pre *= nums[index]

        # post numbers product
        post = 1
        for index in range(len(nums) - 1, -1, -1):
            result[index] *= post
            post *= nums[index]

        return result

s = Solution()

assert s.product_of_array([]) == []
assert s.product_of_array([1]) == [1]
assert s.product_of_array([1,2]) == [2,1]
assert s.product_of_array([1,2,3]) == [6,3,2]
assert s.product_of_array([-1,1,0,-3,3]) == [0,0,9,0,0]
print("all tests passed")