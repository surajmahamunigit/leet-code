# 11.04

class Solution:
    def daily_temp(self, temperatures: list[int]) -> list[int]:
        """Find number of days till the hot day for each day in the given temperatures list.
        temperatures list only contains integers.

        Args:
            temperatures: list of integers representing daily temperatures
        Returns:
            list[int]: number of days till warmer temperatures for each day in the list, else -1
        Time complexity: O(n) - n = len(temperatures)
        Space complexity: O(n)
        """

        # temperatures = [45,85,90,35]

        stack = []
        result = [-1] * len(temperatures)
        for curr_day, curr_temp in enumerate(temperatures):
            while stack and stack[-1][1] < curr_temp:
                stack_day, stack_temp = stack.pop()
                result[stack_day] = curr_day - stack_day
            stack.append((curr_day, curr_temp))

        return result

s = Solution()

assert s.daily_temp([10]) == [-1]
assert s.daily_temp([-5, -10]) == [-1, - 1]
assert s.daily_temp([40, 50]) == [1, -1]
assert s.daily_temp([50, 60, 70, 70, 80]) == [1,1,2,1,-1]
assert s.daily_temp([-50, -40, -30]) == [1,1,-1]
print("all tests passed")
