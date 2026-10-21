# class Solution(object):
#     def minOperations(self, s):
#         n = len(s)
#         arr = []
#         arr_index = []
#         swaps= 0
#         visited = [False]*n

#         for char in s:
#             arr.append((ord(char)- ord('a')))

#         for i, index in enumerate(arr):
#             arr_index.append(( index, arr[i]))

#         arr_index.sort()
        
#         for i in range(n):
#             if visited[i] or arr_index[i][1]== i:
#                 continue
#             else:
#                 j = i
#                 cycle =0
#                 while not visited[j]:
#                     visited[j]= True
#                     j = arr_index[j][1]
#                     cycle+=1
#                 swaps+=cycle -1
#         return swap
class Solution:
    def minOperations(self, s):
        n = len(s)
        mn = mx = s[0]
        isSorted = 1

        for i in range(1, n):
            if s[i] < s[i - 1]:
                isSorted = 0
            mn = min(mn, s[i])
            mx = max(mx, s[i])

        if isSorted: return 0
        if n == 2: return -1
        if s[0] == mn or s[-1] == mx:
            return 1

        for i in range(1, n - 1):
            if s[i] == mn or s[i] == mx:
                return 2

        return 3