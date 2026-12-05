from collections import deque

class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        v = len(adj)
        in_degree = [0] * v

        # Calculate in-degree of every vertex
        for u in range(v):
            for neighbor in adj[u]:
                in_degree[neighbor] += 1

        # Start with all vertices having in-degree 0
        queue = deque([i for i in range(v) if in_degree[i] == 0])
        visited_count = 0

        while queue:
            curr = queue.popleft()
            visited_count += 1

            for neighbor in adj[curr]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        # If not all vertices were visited, there is a cycle
        return visited_count != v