class Solution(object):
    def removeKdigits(self, num, k):
        #increasing monotonic stack - stack[-1]>current = POP
        # nums=int(num)
        stack =[]
        pop_count=0
        n=len(num)
        done=False
        for i in range(n):
            cur=int(num[i])
            while stack and stack[-1]>cur and pop_count<k:
                pop_count+=1
                stack.pop()
                if pop_count==k:
                    done = True
                    break
            stack.append(int(num[i]))
        if pop_count<k:
            remaining = k-pop_count
            stack=stack[:len(stack)-remaining]

        prefix_stack="".join(map(str,stack))
        nums = prefix_stack.lstrip('0')
        m=len(nums)
        if m==0:
            return "0"
        else:
            return nums