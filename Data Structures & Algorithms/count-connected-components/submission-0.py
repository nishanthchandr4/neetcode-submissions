class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = {i:[] for i in range(n)}
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        visited = set()
        def dfs(src, prt):
            visited.add(src)
            for neighbor in adj[src]:
                if neighbor == prt or neighbor in visited:
                    continue
                dfs(neighbor, src)

        count = 0
        for i in range(n):
            if i not in visited:
                dfs(i, -1)
                count += 1
        return count