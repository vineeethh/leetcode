class Solution:
    def maximumLengthSubstring(self, s):
        l=0
        maxi = float('-inf')
        count=defaultdict(int)
        for r in range (len(s)):
            count[s[r]]+=1
            while count[s[r]]>2:
                count[s[l]]-=1
                l+=1
            maxi = max(maxi, r-l+1)
            
        return maxi