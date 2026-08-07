# class Solution(object):
#     def climbStairs(self, n):
#         one, two=1,1
#         for i in range(2,n+1):
#             temp = one
#             one = one + two
#             two = temp
#         return one
class Solution(object):
    def climbStairs(self, n):
        dp = [-1]*(n+1)
        dp[0]=1
        dp[1]=1
        def solve(ind):
            if dp[ind] != -1: return dp[ind]

            left= solve(ind-1)
            right = float('inf') 
            if ind > 1:
                right = solve(ind-2) 
            dp[ind] = (left+ right)
            return dp[ind]
        return solve(n )

