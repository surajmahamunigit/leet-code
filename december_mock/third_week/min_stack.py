# 9.11

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        """Adds number to the stack.
        Time complexity: O(1)
        Space complexity: O(1)
        """

        self.stack.append(val)
        if self.min_stack:
            self.min_stack.append(min(self.min_stack[-1], val))
        else:
            self.min_stack.append(val)

    def pop(self) -> None:
        """Removes the last number from the stack.
        Time complexity: O(1)
        Space complexity: O(1)
        """

        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        """Returns the last number in stack.
        Time complexity: O(1)
        Space complexity: O(1)
        """

        return self.stack[-1]

    def get_min(self) -> int:
        """Returns the minimum number in stack.
        Time complexity: O(1)
        Space complexity: O(1)
        """

        return self.min_stack[-1]

s = MinStack()

s.push(1)
s.push(2)
s.push(3)
assert s.top() == 3
assert s.get_min() == 1
s.push(0)
assert s.top() == 0
assert s.get_min() == 0
print("all tests passed")