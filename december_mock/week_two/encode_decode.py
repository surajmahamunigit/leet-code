# 9.48

class Solution:
    def encode(self, strs: list[str]) -> str:
        """Encode the given list of strings into a single string.
        Args:
            strs: list of strings
        Returns:
            strs: encoded string
        Time complexity: O(n.k) - n = len(strs), k = length of longest string in strs
        Space complexity: O(n.k)
        """

        encoded = []
        for word in strs:
            encoded.append(str(len(word)) + "#" + word)

        return "".join(encoded)

    def decode(self, s: str) -> list[str]:
        """Decode the given encoded string and return list of words.
        Args:
            s: encoded string
        Returns:
            list[str]: decode the given string and return list of words
        Time complexity: O(n) - len(s)
        Space complexity: O(1)
        """

        result = []

        index = 0
        while index < len(s):
            right = index
            while s[right] != "#":
                right += 1

            length = int(s[index : right])
            start = right + 1
            result.append(s[start : start + length])
            index = start + length

        return result

s = Solution()

def roundtrip(strs):
    assert s.decode(s.encode(strs)) == strs

roundtrip([])
roundtrip([""])
roundtrip(["a","b"])
roundtrip(["abc", "xyz"])
roundtrip(["#", "3#a", "12#ab"])
print("all tests passed")