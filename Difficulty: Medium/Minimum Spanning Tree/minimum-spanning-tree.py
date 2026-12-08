import heapq

class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        visited = [False] * len(adj)
        pq = [(0, 0)]  # (weight, vertex)
        total_weight = 0

        while pq:
            w, u = heapq.heappop(pq)
            if visited[u]:
                continue
            visited[u] = True
            total_weight += w

            for v, edge_w in adj[u]:
                if not visited[v]:
                    heapq.heappush(pq, (edge_w, v))

        return total_weight