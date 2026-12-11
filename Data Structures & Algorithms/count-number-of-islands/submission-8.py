class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        res = 0

        def bfs(r,c):
            dirs = [(1,0),(0,1),(-1,0),(0,-1)]
            q = collections.deque([(r,c)])
            while q:
                r,c = q.popleft()
                for dr,dc in dirs:
                    nr, nc = r+dr, c+dc
                    if nr in range(ROWS) and nc in range(COLS) and (nr,nc) not in visited and grid[nr][nc]=="1":
                        q.append((nr,nc))
                        visited.add((nr,nc))
        

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visited and grid[r][c]=="1":
                    bfs(r,c)
                    res += 1
        
        return res