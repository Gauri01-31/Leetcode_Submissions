from collections import Counter
class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        for i , c in Counter(nums).items():
            if c == 1:
                return i
        
        