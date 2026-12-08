class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # start from all treasure chests
        q = deque()
        rows, cols = len(grid), len(grid[0])
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r, c))

        distance = 1
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                dirs = [[0, 1], [0, -1], [1, 0], [-1, 0]]
                for dr, dc in dirs:
                    nr, nc = dr + r, dc + c
                    if nr in range(rows) and nc in range(cols) and grid[nr][nc] == 2**31 - 1:
                        q.append((nr, nc))
                        grid[nr][nc] = distance
            distance += 1