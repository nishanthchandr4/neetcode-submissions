class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        queue = deque()
        minute, fresh = 0, 0

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 2:
                    queue.append((r, c))        
                if grid[r][c] == 1:
                    fresh += 1

        rotten = len(queue)
        neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        while queue and fresh > 0:
            minute += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in neighbors:
                    if min(r + dr, c + dc) < 0 or r + dr == ROW or c + dc == COL: 
                        continue
                    
                    if grid[r + dr][c + dc] == 1:
                        grid[r + dr][c + dc] = 2
                        queue.append((r + dr, c + dc))
                        fresh -= 1

        return minute if fresh == 0 else -1

        
        

        

            




        