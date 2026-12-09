class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        V = len(adj)
        INF = float('inf')

        # graph[u][v] stores the direct edge weight between u and v
        graph = [[INF] * V for _ in range(V)]
        dist = [[INF] * V for _ in range(V)]

        for u in range(V):
            graph[u][u] = 0
            dist[u][u] = 0
            for v, w in adj[u]:
                if w < graph[u][v]:
                    graph[u][v] = w
                    dist[u][v] = w

        min_cycle = INF

        # Floyd-Warshall with cycle detection
        for k in range(V):
            # Check cycles where k is the highest-indexed vertex
            for i in range(k):
                if graph[i][k] == INF:
                    continue
                for j in range(i + 1, k):
                    if graph[k][j] != INF and dist[i][j] != INF:
                        min_cycle = min(min_cycle, dist[i][j] + graph[i][k] + graph[k][j])

            # Standard Floyd-Warshall shortest path update
            for i in range(V):
                if dist[i][k] == INF:
                    continue
                for j in range(V):
                    if dist[k][j] != INF and dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]

        return min_cycle