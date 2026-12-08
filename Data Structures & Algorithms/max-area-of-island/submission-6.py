class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            visited.add((r, c))
            cur_area = 0
            while q:
                r, c = q.popleft()
                dirs = [[0, 1], [-1, 0], [1, 0], [0, -1]]
                cur_area += 1
                for dr, dc in dirs:
                    nr, nc = dr + r, dc + c
                    if nr in range(ROWS) and nc in range(COLS) and (nr, nc) not in visited and grid[nr][nc] == 1:
                        q.append((nr, nc))
                        visited.add((nr, nc))
            return cur_area

        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) not in visited and grid[r][c] == 1:
                    res = max(res, bfs(r, c))
        return res