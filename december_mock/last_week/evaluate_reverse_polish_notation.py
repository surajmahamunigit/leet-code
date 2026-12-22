# 10.31

class Solution:
    def evaluate_rpn(self, tokens: list[str]) -> int:
        """Evaluate the given reverse polish notation and return the result.
        tokens is non-empty and contains only integers and +, -, *, /.
        Args:
            tokens: list of strings representing reverse polish notation
        Returns:
            int: the result of the reverse polish notation
        Time complexity: O(n) - n = len(tokens)
        Space complexity: O(n)
        """

        # tokens = ["3", "2", "+"]

        stack = []  # to store numbers
        for char in tokens:
            if char == "+":
                stack.append(stack.pop() + stack.pop())
            elif char == "-":
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)
            elif char == "*":
                stack.append(stack.pop() * stack.pop())
            elif char == "/":
                b = stack.pop()
                a = stack.pop()
                q = abs(a) // abs(b)

                stack.append(q if (a<0) == (b<0) else -q)    # truncates to zero
            else:
                stack.append(int(char))
        return stack[-1]

s = Solution()

assert s.evaluate_rpn(['1','2','+']) == 3
assert s.evaluate_rpn(['1','2','-']) == -1
assert s.evaluate_rpn(['3','4','*']) == 12
assert s.evaluate_rpn(['12','5','/']) == 2
assert s.evaluate_rpn(['2','3','+','-5','*']) == -25
assert s.evaluate_rpn(['-1','-2','-']) == 1
print("all tests passed")