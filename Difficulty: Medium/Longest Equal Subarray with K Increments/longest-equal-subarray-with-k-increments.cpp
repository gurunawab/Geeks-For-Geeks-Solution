class Solution {
  public:
    int longestEqualK(vector<int>& arr, int k) {
        deque<int> dq;
        long long sum = 0;
        int l = 0, res = 0;
        for (int r = 0; r < arr.size(); r++) {
            sum += arr[r];
            while (!dq.empty() && arr[dq.back()] <= arr[r]) dq.pop_back();
            dq.push_back(r);
            while (1LL * arr[dq.front()] * (r - l + 1) - sum > k) {
                sum -= arr[l++];
                if (dq.front() < l) dq.pop_front();
            }
            res = max(res, r - l + 1);
        }
        return res;
    }
};