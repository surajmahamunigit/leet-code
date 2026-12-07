#10.01

class Solution:
    def two_sum(self, target: int, nums: list[int]) -> list[int]:
        """Find the indices of two numbers that add up to target.
        Args:
            target: target addition
            nums: list of integers
        Returns:
            list[int]: indices of two numbers that add up to target
        Time complexity: O(n) - n = len(nums)
        Space complexity:O(n)
        """
        seen = {}
        for index, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], index]

            seen[num] = index

        return [-1,-1]

s = Solution()

assert s.two_sum(2,[2,3]) == [-1,-1]
assert s.two_sum(3, [1,2,6,3]) == [0,1]
assert s.two_sum(-2, [0,-1,-1,2]) == [1,2]
assert s.two_sum(4, [3,-1,5]) == [1,2]
print("all tests passed")