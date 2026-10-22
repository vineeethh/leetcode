# class Solution(object):
#     def minOperations(self, nums):
#         minCount = float('inf')
#         sortednums = nums.sort()
#         def dfs(num, count):
#             minO= 0
#             if num==sortednum and minCount>count:
#                 return minCount
#             while minCount>count:
#                 nums = rotateLeft(num)
#                 dfs(nums, count+1)
#                 nums = reverse(num)
#                 dfs(nums, count+1)

#     def rotateLeft(self, nums):
#         temp = nums[0]
#         n = len(nums)
#         for i in range (1, n):
#             nums[i]= nums[i-1]
#         nums[n-1]=temp
#         return nums

#     def reverse(self, nums):
#         n = len(nums)
#         for i in range (n//2):
#             nums[i], nums[n-i]= nums[n-i], nums[i]
#         return nums

class Solution(object):
    def minOperations(self, nums):
        n = len(nums)
        zero = nums.index(0)

        def check(step):
            for i in range(1, n):
                prev = (zero + (i - 1) * step) % n
                curr = (zero + i * step) % n

                if nums[prev] > nums[curr]:
                    return False

            return True

        ans = float('inf')

        if check(1):
            ans = min(ans, zero)
            ans = min(ans, n - zero + 2)

        if check(-1):
            ans = min(ans, zero + 2)
            ans = min(ans, n - zero)

        return -1 if ans == float('inf') else ans
