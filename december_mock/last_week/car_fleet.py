# 12.14

class Solution:
    def car_fleets(self, target: int, position: list[int], speed: list[int]) -> int:
        """Find out how many car fleets will cross the target line.

        Args:
            target: target distance from starting mile 0.
            position: list representing starting position of each car
            speed: list representing speed of each car
        Returns:
            int: number of car fleets crossing the target line.
        Time complexity: O(n log n) - n = len(position)
        Space complexity: O(n)
        """

        # target = 10, position = [1,2], speed = [10,20]

        stack = []

        for pos, sp in sorted(zip(position, speed), reverse=True):
            time_needed = (target - pos) / sp
            if stack and stack[-1] >= time_needed:
                continue
            stack.append(time_needed)

        return len(stack)

s = Solution()

assert s.car_fleets(100, [10], [1]) == 1
assert s.car_fleets(100, [10,20], [10,20]) == 2
assert s.car_fleets(100, [10,20], [20,10]) == 1
assert s.car_fleets(5, [1, 2, 3, 4], [1,1,1,1]) == 4
assert s.car_fleets(5, [1, 2, 3, 4], [1,2,3,4]) == 4
assert s.car_fleets(5, [1, 2, 3, 4], [4,3,2,1]) == 1
print("all tests passed")
