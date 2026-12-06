# 1.14

class Solution:
    def contains_duplicate(self, nums: list[int]) -> bool:
        """Find out if the given array nums contains any duplicate.

        Args:
            nums: list of integers
        Returns:
            bool: True if the nums contains duplicate else False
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

assert s.contains_duplicate([1,2,3,1]) == True
assert s.contains_duplicate([1,2,3,4]) == False
assert s.contains_duplicate([1]) == False
assert s.contains_duplicate([4,3,2,1]) == False
assert s.contains_duplicate([1,2,3,4,4]) == True

print("all tets passed")
