class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        if len(edges) != V - 1: return False
        p = list(range(V))
        def find(x):
            while p[x] != x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        for u, v in edges:
            ru, rv = find(u), find(v)
            if ru == rv: return False
            p[ru] = rv
        return True
