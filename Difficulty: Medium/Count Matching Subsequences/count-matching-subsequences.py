class Solution:
    def countWays(self, s1, s2):
        mod, m = 10**9 + 7, len(s2)
        dp = [1] + [0] * m
        for c in s1:
            for j in range(m, 0, -1):
                if c == s2[j - 1]:
                    dp[j] = (dp[j] + dp[j - 1]) % mod
        return dp[m]
