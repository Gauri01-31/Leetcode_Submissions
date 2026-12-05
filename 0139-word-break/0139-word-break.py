class Solution(object):
    def wordBreak(self, s, wordDict):
        """
        :type s: str
        :type wordDict: List[str]
        :rtype: bool
        """
        words = set(wordDict)
        memo = {}
        def can(start):
            if start==len(s):
                return True
            if start in memo:
                return memo[start]
            for end in range(start+1, len(s)+1):
                if s[start:end] in words and can(end):
                    memo[start]= True
                    return True
            memo[start]=False
            return False
        return can(0)