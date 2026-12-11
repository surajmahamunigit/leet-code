# 11.54



class Solution:
    def three_sum(self, nums: list[int]) -> list[list[int]]:
        """Find all the unique triplets that add up to target.

        Args:
            nums: integer array
        Returns:
            list[list[int]]: list of all unique triplets that add up to zero
        Time complexity: O(n^2) - n = len(nums) - for sorting array
        Space complexity: O(1)
        """

        # [-1,-1,2,4]
        result = []
        nums.sort()

        # Fix first number
        for index in range(len(nums)):
            # skip duplicates
            if index > 0 and nums[index] == nums[index - 1]:
                continue

            # Fix remaining two
            left, right = index+1, len(nums) - 1
            while left < right:
                curr_total = nums[index] + nums[left] + nums[right]

                if curr_total < 0:
                    left += 1
                elif curr_total > 0:
                    right -= 1
                else:
                    result.append([nums[index], nums[left], nums[right]])

                    left += 1
                    # skip duplicates
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return result

s = Solution()

assert s.three_sum([0,0,0]) == [[0,0,0]]
assert s.three_sum([0,0,1]) == []
assert s.three_sum([-1,0,1]) == [[-1,0,1]]
assert s.three_sum([-1,0,1,4,3]) == [[-1,0,1]]
assert s.three_sum([-1, 0, 1, 2, -1, -4]) == [[-1,-1,2], [0,1,-1]]
print("all tests passed")
