class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        # n=len(nums)
        # closet = float('inf')
        # for i in range(n-2):
        #     for j in range(i+1,n-1):
        #         for k in range(j+1,n):
        #             curr = nums[i]+nums[j]+nums[k]
        #             if abs(curr - target) < abs(closet-target):
        #                 closet = curr
        # return closet
        nums.sort()
        n=len(nums)
        closet = nums[0]+nums[1]+nums[2]
        for i in range(n-2):
            l, r = i+1 , n-1
            while l < r :
                curr = nums[i] +nums[l] + nums[r]
                if abs(curr-target) < abs(closet - target):
                    closet = curr
                if curr == target:
                    return curr
                elif curr<target:
                    l+=1
                else:
                    r-=1
        return closet