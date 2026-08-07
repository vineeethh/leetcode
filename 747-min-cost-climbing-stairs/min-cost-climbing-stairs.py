class Solution(object):
    def minCostClimbingStairs(self, cost):
        n= len(cost)
        arr=[-1]*(n+1)
        arr[0]=0
        arr[1]=0
        def solve(ind):
            if arr[ind]!=-1:
                return arr[ind]
            left = solve(ind-1)+cost[ind-1]
            right = solve(ind-2)+cost[ind-2]
            arr[ind]=min(left, right)
            return arr[ind]
        return solve(n)