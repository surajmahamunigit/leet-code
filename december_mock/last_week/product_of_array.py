# 1.53

class Solution:
    def product_of_array(self, nums: list[int]) -> list[int]:
        """Find product of array with itself such that result[i] is equal to product of all elements of nums except nums[i].

        Args:
            nums: list of integers
        Returns:
            list[int]: product of array with itself such that result[i] is equal to product of all elements of nums except nums[i]
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(n)
        """

        # nums = [1,2,3,4]

        # pre-element product
        pre = 1
        result = [1] * len(nums)
        for index in range(len(nums)):
            result[index] = pre
            pre *= nums[index]

        # product with post-elements
        post = 1
        for index in range(len(nums)-1, -1,-1):
            result[index] *= post
            post *= nums[index]

        return result

s = Solution()

assert s.product_of_array([1]) == [1]
assert s.product_of_array([1,2,3]) == [6,3,2]
assert s.product_of_array([0,0,3,0,0]) == [0,0,0,0,0]
assert s.product_of_array([-1,-2,-3]) == [6,3,2]
print("all tests passed")