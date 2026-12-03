class Solution:
    def graphColoring(self, adj, m):
        lth=len(adj)
        n2c=[None]*lth
        def ok(cur,clr):
            for nxt in adj[cur]:
                if n2c[nxt]==clr:
                    return False
            return True
        def bt(cur=lth-1):
            if cur<0:
                return True
            ori=n2c[cur]
            for clr in range(m):
                if ok(cur,clr):
                    n2c[cur]=clr
                    if bt(cur-1):
                        return True
                    n2c[cur]=ori
            return False
        return bt()