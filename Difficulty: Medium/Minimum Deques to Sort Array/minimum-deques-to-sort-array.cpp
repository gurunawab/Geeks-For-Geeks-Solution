class Solution {
  public:
    int minDeques(vector<int>& arr) {
        int n = arr.size(), ans = 1, last = n;
        vector<pair<int, int>> v(n);
        for (int i = 0; i < n; i++) v[i] = {arr[i], i};
        sort(v.begin(), v.end());
        for (int i = 0, dir = -1; i < n; i++) {
            if (dir == -1) dir = (v[i].second > last) ? 1 : -1;
            else if (v[i].second < last) ans++, dir = -1;
            last = v[i].second;
        }
        return ans;
    }
};