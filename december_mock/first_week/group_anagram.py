# 9.50

from collections import defaultdict

class Solution:
    def group_anagrams(self, strs: list[str]) -> list[list[str]]:
        """Group all the anagrams strings together and return list.

        Args:
            strs: list of strings
        Returns:
            list[list[str]]: group anagrams together and return list
        Time complexity: O(n) - n = total number of words in string list
        Space complexity: O(n)
        """

        # [abs, dfa, fgs, bas]

        anagrams = defaultdict(list)

        for word in strs:
            count = [0] * 26
            for char in word:
                count[ord(char) - ord("a")] += 1

            anagrams[tuple(count)].append(word)

        return list(anagrams.values())

s = Solution()

assert s.group_anagrams(["a", "a", "b"]) == [["a", "a"], ["b"]]
assert s.group_anagrams(["a", "b"]) == [["a"], ["b"]]
assert s.group_anagrams(["ate", "eat", "car", "race"]) == [["ate", "eat"], ["car"], ["race"]]

print("all tests passed")