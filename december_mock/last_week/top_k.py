# 12.53

class Solution:
    def top_k_numbers(self, nums: list[int], k: int) -> list[int]:
        """Return top k most frequent numbers from the given integer list.
        nums is non-empty integer array.
        Args:
            nums: list of integers with duplicates
            k: number of most frequent numbers
        Returns:
            list[int]: top k most frequent numbers from nums list
        Time complexity: O(n) - n = len(nums)
        Space complexity: O(n)
        """

        # nums = [1,2,1,2,3,1], k = 2

        # count numbers frequency
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        # add the num:frequency to the bucket
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)

        # read top k elements
        result = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                result.append(num)

                if len(result) == k:
                    return result

        return []

s = Solution()

assert s.top_k_numbers([1,], 1) == [1]
assert s.top_k_numbers([1,2], 2) == [1, 2]
assert s.top_k_numbers([1,1,2,3], 1) == [1,]
assert s.top_k_numbers([1,2,3,1,2,1,2,3,6,5], 2) == [1,2]
print("all tests passed")