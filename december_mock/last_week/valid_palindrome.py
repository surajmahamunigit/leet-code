# 8.10

class Solution:
    def valid_palindrome(self, s: str) -> bool:
        """Find out the given string is palindrome or not.

        Args:
            s: given string
        Returns:
            bool: True if the string is palindrome, else False
        Time complexity: O(n) - len(s)
        Space complexity: O(1)
        """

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

assert s.valid_palindrome("") == True
assert s.valid_palindrome("a") == True
assert s.valid_palindrome("ab") == False
assert s.valid_palindrome("race a car") == False
assert s.valid_palindrome("race car") == True
assert s.valid_palindrome(".,") == True
assert s.valid_palindrome("0b") == False
print("all tests passed")