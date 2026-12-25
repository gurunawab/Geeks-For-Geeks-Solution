class Solution {
public:
    long long modPow(long long b, long long e, long long m) {
        long long r = 1;
        for (; e; e >>= 1, b = b * b % m) if (e & 1) r = r * b % m;
        return r;
    }
    int findNthTerm(int n, vector<int>& arr) {
        long long mod = 1e9 + 7, k = arr.size(), prod = 1;
        vector<long long> f(arr.begin(), arr.end());
        for (long long x : f) prod = prod * x % mod;
        f.push_back(prod);
        for (int i = k + 1; i <= n; i++) {
            prod = prod * f[i - 1] % mod * modPow(f[i - k - 1], mod - 2, mod) % mod;
            f.push_back(prod);
        }
        return f[n];
    }
};