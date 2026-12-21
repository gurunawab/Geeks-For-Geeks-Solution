class Solution {
public:
    vector<int> decodeArray(vector<int> &presum) {
        adjacent_difference(presum.begin(), presum.end(), presum.begin());
        return presum;
    }
};