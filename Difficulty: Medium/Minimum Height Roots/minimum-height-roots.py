class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        n = len(adj)
        if n <= 2:
            return list(range(n))

        deg = [len(neighbors) for neighbors in adj]
        leaves = [i for i, d in enumerate(deg) if d == 1]

        rem = n
        while rem > 2:
            rem -= len(leaves)
            new_leaves = []
            for u in leaves:
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 1:
                        new_leaves.append(v)
            leaves = new_leaves

        return leaves