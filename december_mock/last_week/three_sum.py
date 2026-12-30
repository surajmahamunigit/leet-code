# 9.44

class Solution:
    def three_sum(self, nums: list[int]) -> list[list[int]]:
        """Find the three numbers from nums that add up to 0 and return list of all triplets.
        nums is non-empty integer array.
        Args:
            nums: list of integers
        Returns:
            list[list[int]]: list of all triplets numbers that add up to 0
        Time complexity: O(n^2) - n = len(nums)
        Space complexity: O(n)
        """

        # nums = [1, 9, 10, 2, -10]

        # three pointer problem
        results = []
        # fix the first number
        nums.sort()
        for index in range(len(nums)):
            # skip if duplicate
            if index > 0 and nums[index] == nums[index - 1]:
                continue

            # fix remaining two pointers
            left, right = index + 1, len(nums) - 1

            while left < right:
                curr_sum = nums[index] + nums[left] + nums[right]

                if curr_sum < 0:
                    left += 1
                elif curr_sum > 0:
                    right -= 1
                else:
                    results.append([nums[index], nums[left], nums[right]])

                    left += 1
                    # skip if duplicate
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
        return results

s = Solution()

def nomralize(results):
    return sorted(sorted(triplet) for triplet in results)
assert s.three_sum([0,0,0]) == [[0,0,0]]
assert s.three_sum([0,0,-1]) == []
assert s.three_sum([-1,-2,-3]) == []
assert s.three_sum([-1,-2,0,6,3]) == [[-2,-1,3]]
assert s.three_sum([-1,0,1,2,-1,-4]) == [[-1,-1,2], [-1,0,1]]
print("all tests passed.")