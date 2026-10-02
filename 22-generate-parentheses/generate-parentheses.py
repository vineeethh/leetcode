class Solution(object):
    def generateParenthesis(self, n):
        res = []
        def dfs(temp, openP, closeP):
            if openP == closeP==n:
                res.append(temp)
                return
            if openP <=n:
                dfs(temp+'(', openP +1, closeP)
            if openP > closeP:
                dfs(temp+')', openP, closeP+1)
        dfs('', 0, 0)
        return res