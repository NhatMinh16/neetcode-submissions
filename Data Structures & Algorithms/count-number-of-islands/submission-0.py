class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()

        def explore(i, j):
            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]) or grid[i][j] == "0":
                return
            if (i, j) in visited:
                return
            visited.add((i, j))
            explore(i, j + 1)
            explore(i, j - 1)
            explore(i + 1, j)
            explore(i - 1, j)
        
        count = 0
        
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and (i, j) not in visited:
                    explore(i, j)
                    count += 1
        return count
