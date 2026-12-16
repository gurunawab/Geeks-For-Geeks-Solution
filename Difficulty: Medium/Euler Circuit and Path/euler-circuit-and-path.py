class Solution:
    def isEulerCircuit(self, adj):
        vis, q = set(), []
        for i, nbrs in enumerate(adj):
            if nbrs:
                q.append(i)
                vis.add(i)
                break
        for u in q:
            for v in adj[u]:
                if v not in vis:
                    vis.add(v)
                    q.append(v)
        if any(len(adj[i]) > 0 and i not in vis for i in range(len(adj))):
            return 0
        odd = sum(len(nbrs) & 1 for nbrs in adj)
        return 2 if odd == 0 else (1 if odd == 2 else 0)