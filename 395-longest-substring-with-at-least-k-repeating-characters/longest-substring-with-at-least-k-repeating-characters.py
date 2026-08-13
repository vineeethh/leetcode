class Solution(object):
    def longestSubstring(self, s, k):
        res = 0
        
        for unique in range(1, len(set(s)) + 1):
            l = 0
            count = defaultdict(int)
            chars_atleast = 0
            
            for r in range(len(s)):
                count[s[r]] += 1
                if count[s[r]] == k:
                    chars_atleast += 1
                while len(count) > unique:
                    if count[s[l]] == k:
                        chars_atleast -= 1
                    
                    count[s[l]] -= 1
                    if count[s[l]] == 0:
                        del count[s[l]]
                    
                    l += 1
                if len(count) == unique and chars_atleast == unique:
                    res = max(res, r - l + 1)
                    
        return res