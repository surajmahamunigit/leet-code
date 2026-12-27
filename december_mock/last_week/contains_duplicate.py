# 9.13

class Solution:
    def contains_duplicate(self, nums: list[int]) -> bool:
        """Find out if given integer array contains duplicates.

        Args:
            nums: list of integers
        Returns:
            bool: True if the nums contains duplicate number, else False
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(n)
        """

        seen = set()
        for num in nums:
            if num in seen:
                return True

            seen.add(num)

        return False

s = Solution()

assert s.contains_duplicate([]) == False
assert s.contains_duplicate([1]) == False
assert s.contains_duplicate([1,1]) == True
assert s.contains_duplicate([1,1,1]) == True
assert s.contains_duplicate([-1,1,2,3,4]) == False
print("all tests passed")