class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # graph must be connected and acyclic
        adj_list = defaultdict(list)
        for i, j in edges:
            adj_list[i].append(j)
            adj_list[j].append(i)
        
        visited = set()
        def dfs(node, prev):
            # cycle detection and populate visited
            visited.add(node)
            for neighbour in adj_list[node]:
                if neighbour != prev:
                    if neighbour in visited or not dfs(neighbour, node): return False
            return True

        if not dfs(0, -1): return False
        return len(visited) == n # check connected
                
                