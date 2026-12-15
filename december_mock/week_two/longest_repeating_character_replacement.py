# 12.18

class Solution:
    def longest_repeating_character_replacement(self, s: str, k: int) -> int:
        """Find length of longest substring containing same letter with k replacement.

         Args:
             s : given string with uppercase letters
             k: number of character replacements allowed
         Returns:
              int: length of longest substring containing same letter with k replacement
         Time complexity: O(n) - n = len(s)
         Space complexity: O(n)
         """

        # "AAABA", k = 1

        length = 0
        count = {}
        index = 0
        left = index
        max_char_freq = 0
        while index < len(s):
            count[s[index]] = count.get(s[index], 0) + 1
            curr_char_freq = count[s[index]]
            max_char_freq = max(max_char_freq, curr_char_freq)

            if (index - left + 1) - max_char_freq > k:
                count[s[left]] -= 1
                left += 1

            length = max(length, index - left + 1)
            index += 1
        return length

s = Solution()

assert s.longest_repeating_character_replacement("", 1) == 0
assert s.longest_repeating_character_replacement("A", 0) == 1
assert s.longest_repeating_character_replacement("AB", 0) == 1
assert s.longest_repeating_character_replacement("AAB", 1) == 3
assert s.longest_repeating_character_replacement("AABB", 2) == 4
assert s.longest_repeating_character_replacement("AABBC", 1) == 3
print("all tests passed")