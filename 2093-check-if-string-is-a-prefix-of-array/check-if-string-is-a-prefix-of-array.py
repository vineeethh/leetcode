class Solution(object):
    def isPrefixString(self, s, words):
        for char in words:
            n = len(char)
            window = s[0:n]
            if window == char:
                s=s[n:]
            elif s=="":
                break
            else:
                return False
        if s!="":
            return False
        return True
# class Solution(object):
#     def isPrefixString(self, s, words):
#         for word in words:
#             n = len(word)

#             # Extract window
#             window = s[0:n]

#             if window == word:
#                 # Remove matched portion
#                 s = s[n:]
#             else:
#                 return False

#         return s == ""