# 12.32

from collections import defaultdict

class Solution:
    def group_anagrams(self, strs: list[str]) -> list[list[str]]:
        """Group anagram string together and return all the groups as list.
        All words contain lowercase characters.

        Args:
            strs: list of strings with lowercase letters
        Returns: list[list[str]]: list of group of anagrams
        Time complexity: O(n.m) - n = number of words, m = average word length
        Space complexity: O(n.m)
        """

        group = defaultdict(list)

        for word in strs:
            char_count = [0] * 26
            for char in word:
                char_count[ord(char) - ord("a")] += 1

            group[tuple(char_count)].append(word)
        return list(group.values())

s = Solution()

def normalize(group):
    return sorted(sorted(g) for g in group)

assert normalize(s.group_anagrams(["eat","tea","tan","ate","nat","bat"])) == normalize([["bat"],["nat","tan"],["ate","eat","tea"]])
print("test passed")