# 1.53
import math

class Solution:
    def min_eating_rate(self, piles: list[int], h: int) -> int:
        """Find out minimum eating speed for koko to finish all the piles in h hours.

        Args:
            piles: integer array representing number of bananas per pile
            h: time to finish all the piles
        Returns:
            int: minimum eating speed for koko to finish all the piles in h hours
        Time complexity: O(n log m) - n = number of piles, m = max(piles)
        Space complexity: O(1)
        """

        # piles = [1,4,3,2], h = 4
        # eating rate = 1 to 4

        if len(piles) == 0:
            return 0

        result = max(piles)
        left, right = 1, max(piles)

        while left <= right:
            mid = (left + right) // 2
            time_needed = sum(math.ceil(pile / mid) for pile in piles)

            if time_needed <= h:
                result = min(result, mid)
                right = mid - 1
            else:
                left = mid + 1
        return result

s = Solution()

assert s.min_eating_rate([], 2) == 0
assert s.min_eating_rate([1], 2) == 1
assert s.min_eating_rate([1, 2], 2) == 2
assert s.min_eating_rate([1, 2], 3) == 1
assert s.min_eating_rate([1, 2], 4) == 1
assert s.min_eating_rate([1, 2, 4, 7], 5) == 4
print("all tests passed")