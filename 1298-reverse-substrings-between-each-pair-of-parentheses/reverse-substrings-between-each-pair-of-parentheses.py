class Solution(object):
    def reverseParentheses(self, s):
        current = ""
        stack = []
        n = len(s)

        for ch in s:
            if ch =='(':
                stack.append(current)
                current = ""

            elif ch==')':
                current = self.reverse(current)
                temp = stack.pop()
                current = temp + current
            else:
                current+=ch
        return current
    def reverse(self, stri):
        result = ""

        for i in range(len(stri) - 1, -1, -1):
            result += stri[i]
        return result