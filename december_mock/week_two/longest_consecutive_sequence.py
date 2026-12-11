# 11.15

class Solution:
    def longest_consecutive_sequence(self, nums: list[int]) -> int:
        """Return longest consecutive sequence of numbers in given array.

        Args:
            nums: given list of integers
        Returns:
            int: longest consecutive sequence for given integer array
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(n)
        """

        # [1,20,2,4,3,]
        nums_set = set(nums)
        longest = 0

        for num in nums_set:
            if num - 1 in nums_set:
                continue
            else:
                length = 0
                while num + length in nums_set:
                    length += 1

                longest = max(longest, length)


        return longest

s = Solution()

assert s.longest_consecutive_sequence([]) == 0
assert s.longest_consecutive_sequence([1]) == 1
assert s.longest_consecutive_sequence([1,2,3]) == 3
assert s.longest_consecutive_sequence([1,2,3,4]) == 4
assert s.longest_consecutive_sequence([-1,-2,0,3,4]) == 3
assert s.longest_consecutive_sequence([1,-2,3,4]) == 2
assert s.longest_consecutive_sequence([0,0,0,0]) == 1
print("all tests passed")