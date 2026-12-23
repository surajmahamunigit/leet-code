# 12.54

class Solution:
    def largest_rectangle(self, heights: list[int]) -> int:
        """Find the largest rectangle area in the given histogram.

        Args:
            heights: list representing height of each bar, width is equal to 1
        Returns:
            int: largest rectangle area in the given histogram
        Time complexity: O(n) - len(heights)
        Space complexity: O(n)
        """

        # heights = [1,2,3,2,3]

        stack = []
        largest = 0
        for index, height in enumerate(heights):
            start = index
            while stack and stack[-1][1] >= height:
                stack_index, stack_height = stack.pop()
                stack_area = (index - stack_index) * stack_height
                largest = max(largest, stack_area)
                start = stack_index
            stack.append((start, height))

        for index, height in stack:
            stack_area = (len(heights) - index) * height
            largest = max(largest, stack_area)

        return largest

s = Solution()

assert s.largest_rectangle([1]) == 1
assert s.largest_rectangle([1,1]) == 2
assert s.largest_rectangle([1,2]) == 2
assert s.largest_rectangle([1,2,3]) == 4
assert s.largest_rectangle([3,2,1]) == 4
assert s.largest_rectangle([3,1,2]) == 3