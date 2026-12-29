class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if not prerequisites:
            return True

        adjList = {i: [] for i in range(numCourses)}
        for src, dst in prerequisites:
            adjList[src].append(dst)

        visited = set()
        path = set()
        def dfs(src):
            #cycle detected we dont want cycles
            if src in path:
                return False
            if src in visited:
                return True
            
            path.add(src)
            for dst in adjList[src]:
                if not dfs(dst): return False
            
            path.remove(src)
            visited.add(src)
            #no cycle was found
            return True

        for i in range(numCourses):
            if not dfs(i):
                return False
        return True


        
            




        