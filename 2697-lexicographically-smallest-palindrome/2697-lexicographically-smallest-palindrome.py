class Solution:
    def makeSmallestPalindrome(self, s: str) -> str:
        chars = list(s)
        i, j = 0, len(chars) - 1

        while i < j:
            chars[i] = chars[j] = min(chars[i], chars[j])
            i += 1
            j -= 1

        return "".join(chars)