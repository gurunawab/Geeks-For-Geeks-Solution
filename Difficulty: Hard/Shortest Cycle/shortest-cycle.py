from collections import deque

class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        v = len(adj)
        ans = float('inf')

        for start in range(v):
            dist = [-1] * v
            parent = [-1] * v
            dist[start] = 0
            q = deque([start])

            while q:
                u = q.popleft()
                for nxt in adj[u]:
                    if dist[nxt] == -1:
                        dist[nxt] = dist[u] + 1
                        parent[nxt] = u
                        q.append(nxt)
                    elif parent[u] != nxt:
                        ans = min(ans, dist[u] + dist[nxt] + 1)

        return -1 if ans == float('inf') else ans