class Solution {
  public:
    int getMinDiff(vector<int> &arr, int k) {
        sort(arr.begin(), arr.end());
        int n = arr.size(), res = arr[n - 1] - arr[0];
        for (int i = 1; i < n; i++) {
            if (arr[i] < k) continue;
            res = min(res, max(arr[i - 1] + k, arr[n - 1] - k) - min(arr[0] + k, arr[i] - k));
        }
        return res;
    }
};