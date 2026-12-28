class Solution(object):
    def subarraySum(self, nums, k):
        curSum=0
        prevSum={0:1}
        count=0

        for num in nums:
            curSum+=num
            diff = curSum-k
            count+=prevSum.get(diff, 0)
            prevSum[curSum]=prevSum.get(curSum, 0)+1
        return count