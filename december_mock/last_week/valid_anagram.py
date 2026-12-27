# 9.18

class Solution:
    def valid_anagram(self, s: str, t: str) -> bool:
        """Find out if the string s and t are anagrams of each other.
        s, t only contains lowercase letters.
        Args:
            s, t: given strings
        Returns:
            bool: True if s and t are anagrams of each other, else False
        Time complexity: O(n) - n = len(s)
        Space complexity: O(n)
        """

        if len(s) != len(t):
            return False

        count_s = {}
        count_t = {}
        for index in range(len(s)):
            count_s[s[index]] = count_s.get(s[index], 0) + 1
            count_t[t[index]] = count_t.get(t[index], 0) + 1

        return count_t == count_s

s = Solution()

assert s.valid_anagram("car", "mid") is False
assert s.valid_anagram("aab", "cba") is False
assert s.valid_anagram("cab", "bac") is True
print("all tests passed")