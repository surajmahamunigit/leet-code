# 8.28

class Solution:
    def is_anagram(self, s: str, t: str) -> bool:
        """Find given two strings are anagrams of each other.

        Args:
            s, t: given strings
        Returns:
            bool: True if string s and t is anagram, else False
        Time complexity: O(n) - one pass through each string
        Space complexity: O(n) - two frequency dictionary, bounded by string length
        """

        if len(s) != len(t):
            return False

        s_count, t_count = {}, {}
        for index in range(len(s)):
            s_count[s[index]] = s_count.get(s[index], 0) + 1
            t_count[t[index]] = t_count.get(t[index], 0) + 1

        return s_count == t_count

s = Solution()

assert s.is_anagram("a", "b") == False
assert s.is_anagram("car", "race") == False
assert s.is_anagram("anagram", "nagaram") == True
print("all tests passed")
