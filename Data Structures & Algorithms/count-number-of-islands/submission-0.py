class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        def dfs(r, c, visited):
            ROW, COL = len(grid), len(grid[0])
            if(min(r, c) < 0 or r == ROW or c == COL or grid[r][c] == "0" or (r, c) in visited):
                return
            
            visited.add((r, c))

            dfs(r + 1, c, visited)
            dfs(r - 1, c, visited)
            dfs(r, c + 1, visited)
            dfs(r, c - 1, visited)


            
        count = 0
        visited = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r, c) not in visited and grid[r][c] == "1":
                    dfs(r, c, visited)
                    count += 1
        return count