# 11.05

class Solution:
    def largest_rectangle_area(self, heights: list[int]) -> int:
        """Find the largest rectangle area in the given histogram.
        Its non-empty histogram and each bar has width of 1.
        Args:
            heights: list of integers representing height of each bar in histogram
        Returns:
            int: largest rectangle area in the given histogram
        Time complexity: O(n) - n = len(heights)
        Space complexity: O(n)
        """

        # heights = [1,2,3,4,2,1]
        stack = []
        max_area = 0
        for index, height in enumerate(heights):
            start = index
            while stack and stack[-1][1] >= height:
                stack_index, stack_height = stack.pop()
                curr_area = (index - stack_index) * stack_height
                max_area = max(max_area, curr_area)
                start = stack_index
            stack.append((start, height))

        for stack_index, stack_height in stack:
            curr_area = (len(heights) - stack_index) * stack_height
            max_area = max(max_area, curr_area)

        return max_area

s = Solution()

assert s.largest_rectangle_area([1,]) == 1
assert s.largest_rectangle_area([1,2]) == 2
assert s.largest_rectangle_area([1,2,3]) == 4
assert s.largest_rectangle_area([3,2,1]) == 4
assert s.largest_rectangle_area([1,1,1]) == 3
assert s.largest_rectangle_area([1,1,2,3]) == 4
print("all tests passed")