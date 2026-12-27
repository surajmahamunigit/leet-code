# 9.31

class Solution:
    def two_sum(self, target: int, nums: list[int]) -> list[int]:
        """Return the indices of two numbers that add up to target.
        nums is non-empty integer array.
        Args:
            target: target sum
            nums: list of integers
        Returns:
            list[int]: indices of two numbers that add up to target
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(n)
        """


        seen = {}
        for index in range(len(nums)):
            complement = target - nums[index]
            if complement in seen:
                return [seen[complement], index]

            seen[nums[index]] = index

        return []

s = Solution()
assert s.two_sum(3,[1,2,3,4]) == [0,1]
assert s.two_sum(8,[1,2,3]) == []
assert s.two_sum(2,[-1,-2,3]) == [0,2]
print("all tests passed")