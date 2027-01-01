from bisect import bisect_right

class Solution:
    def minDecreasingSub(self, arr):
        t = []
        for x in arr:
            i = bisect_right(t, x)
            if i == len(t): t.append(x)
            else: t[i] = x
        return len(t)