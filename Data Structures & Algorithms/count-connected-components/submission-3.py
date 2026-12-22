class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = defaultdict(list)
        visited = set()
        res = 0
        for i, j in edges:
            adj[i].append(j)
            adj[j].append(i)
        
        def dfs(node, prev):
            visited.add(node)
            for neighbor in adj[node]:
                if neighbor != prev and neighbor not in visited:
                    dfs(neighbor, node)
        
        for node in range(n):
            if node not in visited:
                dfs(node, -1)
                res += 1
        return res