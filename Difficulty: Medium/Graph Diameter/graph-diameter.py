from collections import deque

class Solution:
    def diameter(self, adj: list) -> int:
        def bfs(start):
            dist = [-1] * len(adj)
            dist[start] = 0
            q = deque([start])
            far = start
            while q:
                u = q.popleft()
                far = u
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        q.append(v)
            return far, dist[far]

        u, _ = bfs(0)
        _, ans = bfs(u)
        return ans