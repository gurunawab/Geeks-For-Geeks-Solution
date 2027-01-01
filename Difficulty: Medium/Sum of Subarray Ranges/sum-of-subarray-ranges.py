class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        def f(a):
            s, r = [], 0
            for i in range(len(a) + 1):
                while s and (i == len(a) or a[s[-1]] > a[i]):
                    j = s.pop()
                    r += a[j] * (i - j) * (j - (s[-1] if s else -1))
                s.append(i)
            return r
        return -f([-x for x in arr]) - f(arr)