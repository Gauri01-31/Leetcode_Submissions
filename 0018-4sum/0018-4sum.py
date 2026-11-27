class Solution(object):
    def fourSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        nums.sort()
        n = len(nums)
        res = []
        path = []
        def bckt(start,remaining):
            need = 4 - len(path)
            if need == 0:
                if remaining == 0: 
                    res.append(path[:])
                return
            if nums[n-1]*need < remaining:
                return
            for i in range(start,n-need+1):
                if i > start and nums[i]==nums[i-1]:
                    continue
                if nums[i]* need> remaining:
                    break
                path.append(nums[i])
                bckt(i + 1, remaining - nums[i])
                path.pop()
        bckt(0,target)
        return res