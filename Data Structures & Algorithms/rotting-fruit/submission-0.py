class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rotten = set()
        q = deque()
        fresh = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 2:
                    rotten.add((r, c))
                    q.append([r, c])
                elif grid[r][c] == 1:
                    fresh += 1

        def rotting(r, c):
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or grid[r][c] == 0 or (r, c) in rotten:
                return
            
            rotten.add((r, c))
            q.append([r, c])
            nonlocal fresh 
            fresh -= 1

        minutes = 0
        while q and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                rotting(r - 1, c)
                rotting(r + 1, c)
                rotting(r, c - 1)
                rotting(r, c + 1)
            minutes += 1

        return minutes if fresh == 0 else -1
