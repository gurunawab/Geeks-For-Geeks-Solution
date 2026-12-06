class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        v = len(adj)
        ans = [[] for _ in range(v)]

        for start in range(v):
            stack = list(adj[start])
            vis = set(stack)
            while stack:
                node = stack.pop()
                ans[node].append(start)
                for nxt in adj[node]:
                    if nxt not in vis:
                        vis.add(nxt)
                        stack.append(nxt)

        return ans