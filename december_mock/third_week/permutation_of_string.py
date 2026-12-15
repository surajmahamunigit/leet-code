# 11.06



class Solution:
    def check_inclusion(self, s: str, t: str) -> bool:
        """Find if any permutation of string t exist in string s.

        Args:
            s: string to look within
            t: strings permutation to look for within string s
        Returns:
            bool: True if permutation of string t exist in s, else False
        Time complexity: O(n1+n2) - n1 = len(s), n2 = len(t)
        Space complexity: O(1)
        """

        # s = "abcs", t = "ab"

        if len(s) < len(t):
            return False

        # count character freq in string t
        count_t = [0] * 26
        count_s = [0] * 26
        for index in range(len(t)):
            count_t[ord(t[index]) - ord("a")] += 1
            count_s[ord(s[index]) - ord("a")] += 1

        if count_s == count_t:
            return True

        # check in remaining string s
        left = 0
        for index in range(len(t), len(s)):
            count_s[ord(s[left]) - ord("a")] -= 1
            left += 1
            count_s[ord(s[index]) - ord("a")] += 1

            if count_s == count_t:
                return True
        return False

s = Solution()

assert s.check_inclusion("", "") is True
assert s.check_inclusion("a", "a") is True
assert s.check_inclusion("a", "ab") is False
assert s.check_inclusion("ab", "b") is True
assert s.check_inclusion("abdf", "df") is True
assert s.check_inclusion("abcdefg", "ad") is False
print("all tests passed")