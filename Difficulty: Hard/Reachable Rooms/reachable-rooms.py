class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        adj = [[] for _ in range(n + 1)]
        rev = [[] for _ in range(n + 1)]
        for u, v in gates:
            adj[u].append(v)
            rev[v].append(u)

        # 1. Reversed graph par iterative DFS chalakar finishing order nikaalein
        vis = [False] * (n + 1)
        order = []
        for i in range(1, n + 1):
            if not vis[i]:
                stack = [(i, 0)]
                vis[i] = True
                while stack:
                    u, idx = stack[-1]
                    if idx < len(rev[u]):
                        stack[-1] = (u, idx + 1)
                        v = rev[u][idx]
                        if not vis[v]:
                            vis[v] = True
                            stack.append((v, 0))
                    else:
                        order.append(u)
                        stack.pop()

        # 2. order[-1] ab sink SCC ka hissa hai; rev par BFS se poora component aur reachability check karein
        cand = order[-1]
        vis = [False] * (n + 1)
        vis[cand] = True
        q = [cand]
        for u in q:
            for v in rev[u]:
                if not vis[v]:
                    vis[v] = True
                    q.append(v)

        if len(q) != n:
            return 0

        # 3. Sink SCC ke total rooms ginne ke liye forward graph (adj) par BFS
        comp = {cand}
        q = [cand]
        for u in q:
            for v in adj[u]:
                if v not in comp:
                    comp.add(v)
                    q.append(v)

        return len(comp)