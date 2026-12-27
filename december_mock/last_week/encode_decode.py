# 1.15

class Solution:
    def encode(self, strs: list[str]) -> str:
        """Encode the given list of strings and return.
        strs is non-empty list of strings.
        Args:
            strs: list of strings
        Returns:
            str: encoded string containing all strings from strs
        Time complexity: O(n.m) - n = len(strs), m = average length of word
        Space complexity: O(n.m)
        """

        # strs = ["apple", "banana", "cherry"]
        encoded = []
        for word in strs:
            word_len = str(len(word))
            encoded.append(word_len + "#" + word)
        return "".join(encoded)

    def decode(self, s: str) -> list[str]:
        """Decode the given string and return a list of strings.

        Args:
             s: given encoded string
        Returns:
            list[str]: list of decoded strings
        Time complexity: O(n) - n = len(s)
        Space complexity: O(1)
        """

        result = []
        index = 0
        while index < len(s):
            end = index
            while s[end] != "#":
                end += 1

            start = end + 1
            word_len = int(s[index: end])
            result.append(s[start : start + word_len])
            index = start + word_len

        return result

s = Solution()

assert s.decode(s.encode(["hello"])) == ["hello"]
assert s.decode(s.encode(["green", "blue", "orange"])) == ["green", "blue", "orange"]
assert s.decode(s.encode(["", "a#b", "12"])) == ["","a#b", "12"]
assert s.decode(s.encode(["ambdgshks", "x"])) == ["ambdgshks", "x"]