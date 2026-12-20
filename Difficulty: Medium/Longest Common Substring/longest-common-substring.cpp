class Solution {
  public:
    int longCommSubstr(string& s1, string& s2) {
        int m = s2.size(), res = 0;
        vector<int> dp(m + 1, 0);
        for (char c : s1)
            for (int j = m; j >= 1; --j)
                if (c == s2[j - 1])
                    res = max(res, dp[j] = dp[j - 1] + 1);
                else
                    dp[j] = 0;
        return res;
    }
};