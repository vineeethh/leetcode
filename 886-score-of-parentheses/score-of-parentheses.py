class Solution(object):
    def scoreOfParentheses(self, s):

        stack = [0]
        for char in s:
            if char == '(':
                stack.append(0)
            else:
                temp = stack.pop()
                stack[-1] += max(2*temp, 1)
        return stack.pop()