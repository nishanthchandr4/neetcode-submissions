class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        

        def bfs(queue, visited):
            ROW, COL = len(grid), len(grid[0])
            length = 0
            
            neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
            while queue:
                length += 1
                for _ in range(len(queue)): 
                    r, c = queue.popleft()
                    for dr, dc in neighbors:
                        if min(r + dr, c + dc) < 0 or r + dr == ROW or c + dc == COL or (r + dr, c + dc) in visited or grid[r + dr][c + dc] == -1:
                            continue

                        if grid[r + dr][c + dc] == 2147483647:
                            grid[r + dr][c + dc] = length
                        
                        visited.add((r + dr, c + dc))
                        queue.append((r + dr, c + dc))
            
            


        queue = deque()
        visited = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):

                if grid[r][c] == 0:
                    queue.append((r, c))
                    visited.add((r, c))

        
        bfs(queue, visited)

                    