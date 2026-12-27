# 9.38
from collections import defaultdict

class Solution:
    def group_anagrams(self, strs: list[str]) -> list[list[str]]:
        """Group the anagrams together from given strs and return list.

        Args:
            strs: list of strings
        Returns:
            list[list[str]]: list of group of anagrams
        Time complexity: O(n) - n = total number of characters in strs
        Space complexity: O()
        """

        group = defaultdict(list)

        for word in strs:
            count = [0] * 26
            for char in word:
                count[ord(char) - ord("a")] += 1

            group[tuple(count)].append(word)
        return list(group.values())

s = Solution()

assert s.group_anagrams(["eat","tea","tan","ate","nat","bat"]) == [["bat"],["nat","tan"],["ate","eat","tea"]]
print("all tests passed")