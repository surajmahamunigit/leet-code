# 6.22
from collections import defaultdict


class Solution:
    def group_anagrams(self, strs: list[str]) -> list[list[str]]:
        """Find and group anagram string and return list. given list only contains lowercase characters.
        Args:
            strs: given list of strings
        Returns:
            list[list[str]]: group anagram strings together and return list
        Time complexity: O(n.k) - n = total number of words in given strs, k = length of the longest word
        Space complexity: O(n.k)
        """

        anagrams = defaultdict(list)
        for word in strs:
            count = [0] * 26
            for char in word:
                if not "a" <= char <= "z":
                    raise ValueError(f"Invalid value: {char!r}")

                count[ord(char) - ord("a")] += 1

            anagrams[tuple(count)].append(word)

        return list(anagrams.values())

s = Solution()

assert s.group_anagrams([""]) == [[""]]
assert s.group_anagrams(["ate"]) == [["ate"]]
assert s.group_anagrams(["eat", "ate", "tea"]) == [["eat", "ate", "tea"]]
assert s.group_anagrams(["eat", "car", "table"]) == [["eat"], ["car"], ["table"]]
assert s.group_anagrams(["eAt", "ate", "car", "table"]) == [["eat", "ate"], ["car"], ["table"]]
print("all tests passed")