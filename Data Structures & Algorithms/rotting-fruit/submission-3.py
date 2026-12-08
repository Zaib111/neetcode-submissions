class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        num_fresh = 0
        rows, cols = len(grid), len(grid[0])
        q = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    num_fresh += 1

        if num_fresh == 0: return 0
        
        time = 1
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                dirs = [[0, 1], [1, 0], [0, -1], [-1, 0]]
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if nr in range(rows) and nc in range(cols) and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        num_fresh -= 1
                        if num_fresh == 0:
                            return time
            time += 1
            
        return -1