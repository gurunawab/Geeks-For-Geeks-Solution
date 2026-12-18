class Solution {
public:
    vector<int> shortestPath(vector<vector<vector<int>>> &adj, int src, int dest) {
        int n = adj.size();
        vector<int> dist(n + 1, 1e9);
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
        pq.push({dist[dest] = 0, dest});
        while (!pq.empty()) {
            auto [d, u] = pq.top(); pq.pop();
            if (d > dist[u]) continue;
            for (auto &e : adj[u - 1])
                if (d + e[1] < dist[e[0]])
                    pq.push({dist[e[0]] = d + e[1], e[0]});
        }
        if (dist[src] == 1e9) return {-1};
        vector<int> path = {src};
        for (int u = src; u != dest; ) {
            int nxt = 1e9;
            for (auto &e : adj[u - 1])
                if (dist[e[0]] + e[1] == dist[u]) nxt = min(nxt, e[0]);
            path.push_back(u = nxt);
        }
        return path;
    }
};