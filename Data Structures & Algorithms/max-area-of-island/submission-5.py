class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        def bfs(r, c, visited):
            ROW, COL = len(grid), len(grid[0])
            queue = deque()
            visited.add((r, c))
            queue.append((r, c))
            
            
            area = 1
            neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
            while queue:
                r, c = queue.popleft()
                for dr, dc in neighbors:
                    if min(r + dr, c + dc) < 0 or r + dr == ROW or c + dc == COL or (r + dr, c + dc) in visited or grid[r + dr][c + dc] == 0:
                        continue
                    
                    visited.add((r + dr, c + dc))
                    queue.append((r + dr, c + dc))
                    area += 1
            
            return area
                    

        visited = set()
        maxArea = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 and (r, c) not in visited:
                    maxArea = max(bfs(r, c, visited), maxArea)

        return maxArea
                
