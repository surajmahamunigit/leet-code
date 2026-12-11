# 10.26

class Solution:
    def valid_palindrome(self, s: str) -> bool:
        """Find out if the given string is valid palindrome or not.

        Args:
            s: given string
        Returns:
            bool: True if the string is valid palindrome, else False
        Time complexity: O(n) - n = len(s)
        Space complexity: O(n)
        """

        # s = "abGcX#s"
        result = []
        for char in s:
            if not char.isalnum():
                continue

            result.append(char.lower()) # made it lowercase before saving

        return result == result[::-1]

    def two_pointer_solution(self, s: str) -> bool:
        """Using two pointer solution for space complexity O(1)."""

        left, right = 0, len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True

s = Solution()

assert s.valid_palindrome("") is True
assert s.valid_palindrome("a") is True
assert s.valid_palindrome("aA") is True
assert s.valid_palindrome("ab") is False
assert s.valid_palindrome("a1") is True
assert s.valid_palindrome("ab#ba") is True
assert s.valid_palindrome("A man, a plan, a canal: Panama") is True
print("all tests passed")