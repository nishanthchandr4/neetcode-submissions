class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        ROW, COL = len(heights), len(heights[0])

        def dfs(r, c, visited):
            visited.add((r, c))
            neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
            for dr, dc in neighbors:
                if not ((r + dr, c + dc) in visited or min(r + dr, c + dc) < 0 or r + dr == ROW or c + dc == COL):
                    if heights[r][c] <= heights[r + dr][c + dc]:
                        dfs(r + dr, c + dc, visited)



        atlanticVisited = set()
        pacificVisited = set()

        for c in range(COL):
            if (0, c) not in pacificVisited:
                pacificVisited.add((0, c))
                dfs(0, c, pacificVisited)
            if (ROW - 1, c) not in atlanticVisited:
                atlanticVisited.add((ROW - 1, c))
                dfs(ROW - 1, c, atlanticVisited)
        
        for r in range(ROW):
            if (r, 0) not in pacificVisited:
                pacificVisited.add((r, 0))
                dfs(r, 0, pacificVisited)
            if (r, COL - 1) not in atlanticVisited:
                atlanticVisited.add((r, COL - 1))
                dfs(r, COL - 1, atlanticVisited)
        
        return [[r, c] for r, c in pacificVisited & atlanticVisited]

            
    

