from collections import Counter
class Solution(object):
    def minDeletion(self, s, k):
        counts = Counter(s)
        if len(counts)<=k:
            return 0
        else:
            sorted_arr = sorted(counts.values(), reverse=True)
            deletion =0
            while len(sorted_arr) >k:
                deletion+=sorted_arr.pop()
            return deletion
