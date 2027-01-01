# 10.26

class Solution:
    def length_of_longest_substring(self, s: str) -> int:
        """Find the length of longest substring without repeating character.
        Given string only contains lowercase characters.

        Args:
            s: given string
        Returns:
            int: length of longest substring without repeating character
        Time complexity: O(n) - n = len(s)
        Space complexity: O(1)
        """

        # sliding window problem
        # s = "abcad"

        if len(s) == 0:
            return 0

        longest = 0
        seen = set()
        index = 0
        start = index
        while index < len(s):

            while s[index] in seen:
                seen.remove(s[start])
                start += 1

            seen.add(s[index])
            longest = max(longest, index - start + 1)
            index += 1
        return longest

s = Solution()

assert s.length_of_longest_substring("") == 0
assert s.length_of_longest_substring("a") == 1
assert s.length_of_longest_substring("aa") == 1
assert s.length_of_longest_substring("aab") == 2
assert s.length_of_longest_substring("abab") == 2
assert s.length_of_longest_substring("abcabc") == 3
assert s.length_of_longest_substring("aaaaa") == 1
assert s.length_of_longest_substring("pklbnm") == 6
print("all tests passed")