# 6.37

from collections import defaultdict

class Solution:
    def top_k_frequent(self, nums: list[int], k: int) -> list[int]:
        """Return top k most frequent integer numbers from the given list.
        Args:
            nums: list of integers
            k: number of most frequent integers
        Returns:
            list[int]: list of most frequent k integers
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(n)
        """

        # [1,2,3,4,5,6], k = 2

        # count the frequency
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        # add to bucket
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)

        # return top k
        result = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                result.append(num)

                if len(result) == k:
                    return result
        return []

s = Solution()

assert s.top_k_frequent([], 1) == []
assert s.top_k_frequent([1], 1) == [1]
assert s.top_k_frequent([1,2,3,1], 3) == [1,2,3]
assert s.top_k_frequent([1,2,3,8,9,3,2,1], 3) == [1,2,3]
assert s.top_k_frequent([-1,0,-1,3,2], 5) == []

print("all tests passsed")