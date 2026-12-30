class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        def dfs(src, adj, visit, path, topSort):
            if src in path:
                return False
            if src in visit:
                return True

            visit.add(src)
            path.add(src)
            for neighbor in adj[src]:
                if not dfs(neighbor, adj, visit, path, topSort):
                    return False
            topSort.append(src)
            path.remove(src)
            return True

        adj = {}
        for i in range(numCourses):
            adj[i] = []
        for a, b in prerequisites:
            adj[a].append(b)
        
        topSort = []
        visit = set()
        path = set()
        for i in range(numCourses):
            if not dfs(i, adj, visit, path, topSort):
                return []
        return topSort