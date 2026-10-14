class Solution(object):
    def lengthOfLongestSubstring(self, s):
        maxi = 0
        l = 0
        n = len(s)
        count = defaultdict(int)

        for r in range ( n):
            count[s[r]]+=1
            while count[s[r]]>1:
                count[s[l]]-=1
                l+=1
            maxi = max(maxi, r-l+1)
                
        return maxi