class Solution(object):
    def maxSubarrayLength(self, nums, k):
        res = 0
        count = defaultdict(int)
        l=0
        for r in range(len(nums)):
            count[nums[r]]+=1
            while count[nums[r]] > k:
                count[nums[l]]-=1
                l+=1
            res = max(res, r-l+1)
        return res


#hashmap
#how to know the frequency of each subarray? hackmap array iteraate