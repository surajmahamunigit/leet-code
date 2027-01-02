# 4.42

class Solution:
    def longest_repeating_character(self, s: str, k: int) -> int:
        """Find the length of longest repeating character in string s with k replacements.
        Given string is non-empty and only contains uppercase characters.

        Args:
            s: given string with uppercase letters only
            k: number of character replacements allowed
        Returns:
            int: length of the longest repeating character
        Time complexity: O(n) - n = len(s)
        Space complexity: O(1)
        """

        # s = "ABCAAB", k = 2 -> 5

        # Sliding window problem

        start = 0
        char_count = [0] * 26   # 26 uppercase letters
        max_char_count = 0
        longest = 0
        for index in range(len(s)):
            char_count[ord(s[index]) - ord("A")] += 1
            max_char_count = max(max_char_count, char_count[ord(s[index]) - ord("A")])

            if (index - start + 1) - max_char_count > k:
                char_count[ord(s[start]) - ord("A")] -= 1
                start += 1

            longest = max(longest, index - start + 1)
        return longest

s = Solution()

assert s.longest_repeating_character("A", 0) == 1
assert s.longest_repeating_character("AB", 1) == 2
assert s.longest_repeating_character("ABC", 1) == 2
assert s.longest_repeating_character("AABC", 1) == 3
assert s.longest_repeating_character("AXAAB", 2) == 5
assert s.longest_repeating_character("AABABBA", 1) == 4
print("all tests passed")