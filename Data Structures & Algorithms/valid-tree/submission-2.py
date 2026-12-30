class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = {i: [] for i in range(n)}
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        
        visited = set()
        def dfs(src, prt):
            visited.add(src)
            for neighbor in adj[src]:
                if neighbor == prt:
                    continue
                if neighbor in visited:
                    return False
                if not dfs(neighbor, src):
                    return False
            return True
        
        return dfs(0, -1) and len(visited) == n
 
            
        