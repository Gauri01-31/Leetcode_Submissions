class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        cur = ""
        for w in words:
            cur += w
            if cur == s:
                return True
            if len(cur) > len(s):
                return False
        return False

        