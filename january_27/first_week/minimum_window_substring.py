# 7.09

class Solution:
    def min_window(self, s: str, t: str) -> str:
        """Find the minimum window of string s that contains every character in string t including duplicates.
        Given string contain lowercase and uppercase characters.

        Args:
            s: string to look within
            t: string to look for
        Returns:
            str: minimum window of string s that contains every character in string t including duplicates.
        Time complexity: O(n + m) - n = len(s), m = len(t)
        Space complexity: O(1)
        """

        # s = "abcdF", t = "abc"

        # Sliding window problem

        if len(t) > len(s):
            return ""

        # character count string t
        count_t = {}
        for char in t:
            count_t[char] = count_t.get(char, 0) + 1

        # Check the string s for minimum window
        have = 0
        need = len(count_t)     # for unique characters in string t
        smallest = float("inf")
        result = [-1,-1]    # for string s valid window
        count_s = {}
        left = 0
        for index in range(len(s)):
            char = s[index]

            count_s[char] = count_s.get(char, 0) + 1

            if char in count_t and count_t[char] == count_s[char]:
                have += 1

            while have == need:

                if (index - left + 1) < smallest:
                    result = [left, index]
                    smallest = index - left + 1

                count_s[s[left]] -= 1
                if s[left] in count_t and count_t[s[left]] > count_s[s[left]]:
                    have -= 1
                left += 1
        start, end = result
        return s[start: end+1] if smallest != float("inf") else ""

s = Solution()

assert s.min_window("a", "bfv") == ""
assert s.min_window("abcd", "d") == "d"
assert s.min_window("abab", "bb") == "bab"
assert s.min_window("ABCD", "AD") == "ABCD"
assert s.min_window("XGEAABCD", "cf") == ""
assert s.min_window("XGEAABCD", "EB") == "EAAB"
print("all tests passed")