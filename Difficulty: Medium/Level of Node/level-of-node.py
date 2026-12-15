from collections import deque

class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        q, vis = deque([(0, 0)]), {0}
        while q:
            u, d = q.popleft()
            if u == x:
                return d
            for v in adj[u]:
                if v not in vis:
                    vis.add(v)
                    q.append((v, d + 1))
        return -1