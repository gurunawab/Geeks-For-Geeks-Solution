class Solution {
public:
    vector<int> pointCounts(int n, vector<vector<int>> &intervals) {
        vector<int> res(n);
        for (auto &v : intervals) {
            res[v[0]] += v[2];
            if (v[1] + 1 < n) res[v[1] + 1] -= v[2];
        }
        for (int i = 1; i < n; i++) res[i] += res[i - 1];
        return res;
    }
};