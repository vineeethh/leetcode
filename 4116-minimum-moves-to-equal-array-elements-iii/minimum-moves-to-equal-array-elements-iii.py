class Solution(object):
    def minMoves(self, nums):
        count = 0
        ans = 0
        maximum = nums[0]

        for num in nums:
            if maximum < num:
                ans += (num - maximum) * count
                maximum = num
            elif num < maximum:
                ans += maximum - num

            count += 1

        return ans