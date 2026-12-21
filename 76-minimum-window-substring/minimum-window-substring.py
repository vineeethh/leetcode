class Solution(object):
    def minWindow(self, s, t):
        need = Counter(t)
        window={}
        
        have =0
        required=len(need)

        res =[-1,-1]
        res_len=float('inf')
        left=0

        for right in range(len(s)):
            c=s[right]
            window[c]=window.get(c, 0)+1

            if c in need and window[c]==need[c]:
                have+=1
            while have ==required:
                if (right-left+1) < res_len:
                    res_len=right-left+1
                    res =[left,right]
                
                left_char=s[left]
                window[left_char]-=1
                if left_char in need and window[left_char]<need[left_char]:
                    have-=1
                left+=1
        l,r=res
        return s[l:r+1]