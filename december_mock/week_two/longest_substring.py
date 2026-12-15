# 11.55

class Solution:
    def longest_length(self, s: str) -> int:
        """Find length of longest substring without duplicate characters.

        Args:
            s: given string with lowercase characters
        Returns:
            int: length of the longest substring without duplicate character
        Time complexity: O(n) - n = leng(s)
        Space complexity: O(n)
        """

        # abcafd
        length = 0
        left = 0
        right = left
        seen = set()
        while right < len(s):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            length = max(length, right - left + 1)
            seen.add(s[right])
            right += 1
        return length

s = Solution()

assert s.longest_length("") == 0
assert s.longest_length("a") == 1
assert s.longest_length("aa") == 1
assert s.longest_length("ab") == 2
assert s.longest_length("abc") == 3
assert s.longest_length("adbdcd") == 3
assert s.longest_length("abcdfg") == 6
print("all tests passed")