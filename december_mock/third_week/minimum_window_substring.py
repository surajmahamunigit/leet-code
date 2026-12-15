# 11.40

class Solution:
    def min_window_substring(self, s: str, t: str) -> str:
        """Find minimum window of string s that contains all characters of string t.

        Args:
            s: string to look within
            t: string to look for
        Returns:
            str: smallest substring of s that contains string t
        Time complexity: O(n1+n2) - n1 = len(s), n2 = len(t)
        Space complexity: O(1)
        """

        # s = "abcdfgh", t = "dg"

        if t == "":
            return ""

        # character freq count string t
        count_t = {}
        for char in t:
            count_t[char] = count_t.get(char, 0) + 1

        # character frequency count string s
        have = 0
        need = len(count_t)
        result = [-1, -1]
        length = float('inf')
        left = 0
        count_s = {}
        for index in range(len(s)):

            # add character to the count_s
            count_s[s[index]] = count_s.get(s[index], 0) + 1

            # check if curr_char is in t
            if s[index] in count_t and count_t[s[index]] == count_s[s[index]]:
                have += 1

            while have == need:

                # record length only if smallest so far
                if (index - left + 1) < length:
                    length = index - left + 1
                    result = [left, index]

                # remove left side character and check again
                count_s[s[left]] -= 1

                if s[left] in count_t and count_t[s[left]] > count_s[s[left]]:
                    have -= 1

                left += 1

        start, end = result
        return s[start: end + 1] if length != float("inf") else ""

s = Solution()

assert s.min_window_substring("abc", "a") == "a"
assert s.min_window_substring("ab", "c") == ""
assert s.min_window_substring("abcdefg", "dg") == "defg"
print("all tests passed")
