# 2.22

class Solution:
    def longest_consecutive_sequence(self, nums: list[int]) -> int:
        """Find the longest consecutive sequence in the given integer array.
        Array may contain duplicates.

        Args:
            nums: list of integers
        Returns:
            int: longest consecutive sequence
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(n) - for num_set
        """

        # nums = [10,20,4,2,3,1]
        longest = 0
        nums_set = set(nums)

        for num in nums_set:
            if num - 1 in nums_set:
                continue

            length = 0
            while num + length in nums_set:
                length += 1

            longest = max(longest, length)
        return longest

s = Solution()

assert s.longest_consecutive_sequence([0,3,2,1]) == 4
assert s.longest_consecutive_sequence([1, 10, 100, 100]) == 1
assert s.longest_consecutive_sequence([1, 10, 100, 2, 3]) == 3
assert s.longest_consecutive_sequence([1, 10, 100, -2, 3]) == 1
print("all tests passed")