class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        n = len(obstacleGrid[0])
        dp = [0]*n
        dp[0]=1
        for i in obstacleGrid:
            for j in range(n):
                if i[j] == 1:
                    dp[j]=0
                elif j >0:
                    dp[j] += dp[j-1]
        return dp[-1]