# 8.16

class Solution:
    def valid_parentheses(self, s: str) -> bool:
        """Find out if the given string has valid parentheses.
        String s is non-empty.
        Args:
            s: given string containing only opening and closing brackets
        Returns:
            bool: True if the string s contains valid parentheses
        Time complexity: O(n) - n = len(s)
        Space complexity: O(n)
        """

        # s = [()]

        closed = {"}": "{", "]": "[", ")": "("}
        stack = []  # to store open brackets in order
        for char in s:
            if char in closed:
                if stack and stack[-1] == closed[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)
        return not stack

s = Solution()


assert s.valid_parentheses("[]") is True
assert s.valid_parentheses("{}") is True
assert s.valid_parentheses("()") is True
assert s.valid_parentheses("[][]") is True
assert s.valid_parentheses("{}[]") is True
assert s.valid_parentheses("()[]{}") is True
assert s.valid_parentheses("{[()]}") is True
assert s.valid_parentheses("{[])") is False
assert s.valid_parentheses("([)]") is False
print("all tests passed")