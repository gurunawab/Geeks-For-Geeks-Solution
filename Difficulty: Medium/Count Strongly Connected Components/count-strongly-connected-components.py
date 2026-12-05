class Solution:
    def countSCC(self, adj):
        v = len(adj)
        visited = [False] * v
        order = []

        # Step 1: Iterative DFS to compute finishing order
        for start in range(v):
            if visited[start]:
                continue
            stack = [(start, 0)]
            visited[start] = True
            while stack:
                node, idx = stack[-1]
                if idx < len(adj[node]):
                    stack[-1] = (node, idx + 1)
                    nxt = adj[node][idx]
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append((nxt, 0))
                else:
                    stack.pop()
                    order.append(node)

        # Step 2: Build the transpose (reversed) graph
        rev_adj = [[] for _ in range(v)]
        for u in range(v):
            for nxt in adj[u]:
                rev_adj[nxt].append(u)

        # Step 3: Traverse reversed graph in reverse finishing order
        visited = [False] * v
        scc_count = 0

        for start in reversed(order):
            if visited[start]:
                continue
            scc_count += 1
            stack = [start]
            visited[start] = True
            while stack:
                node = stack.pop()
                for nxt in rev_adj[node]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        stack.append(nxt)

        return scc_count