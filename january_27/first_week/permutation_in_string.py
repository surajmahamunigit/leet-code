# 5.26

class Solution:
    def permutation_in_string(self, s1: str, s2: str) -> bool:
        """Find if permutation of string s1 exist in string s2.
        Both string are non-empty and contain only lowercase characters.

        Args:
            s1: string to look permutation for
            s2: string to look within for permutation of s1
        Returns:
              bool: True if permutation of string s1 exist in s2, else False
        Time complexity: O(n) - len(s2)
        Space complexity: O(1)
        """

        # s1 = "ab", s2 = "abdef"

        # Sliding window problem
        if len(s1) > len(s2):
            return False

        # character count string s1 and s2
        count_s1 = [0] * 26     # lowercase characters only
        count_s2 = [0] * 26
        for index in range(len(s1)):
            count_s1[ord(s1[index]) - ord("a")] += 1
            count_s2[ord(s2[index]) - ord("a")] += 1

        if count_s1 == count_s2:
            return True

        # check in the remaining s2 while keeping window length same
        start = 0
        for index in range(len(s1), len(s2)):
            count_s2[ord(s2[index]) - ord("a")] += 1
            count_s2[ord(s2[start]) - ord("a")] -= 1
            start += 1

            if count_s1 == count_s2:
                return True

        return False

s = Solution()

assert s.permutation_in_string("ab", "d") == False
assert s.permutation_in_string("a", "b") == False
assert s.permutation_in_string("ab", "ab") == True
assert s.permutation_in_string("ab", "bac") == True
assert s.permutation_in_string("ab", "bdca") == False
assert s.permutation_in_string("ab", "acb") == False
assert s.permutation_in_string("ab", "xyzdefbad") == True
print("all tests passed")

