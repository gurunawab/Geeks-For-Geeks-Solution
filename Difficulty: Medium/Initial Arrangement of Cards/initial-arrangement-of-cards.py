from collections import deque

class Solution:
    def rotation(self, n: int) -> list[int]:
        q = deque()
        for k in range(n, 0, -1):
            q.appendleft(k)
            q.rotate(k % len(q))
        return list(q)