"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        old_to_clone = {None: None}

        def dfs(node):
            if node in old_to_clone:
                return old_to_clone[node]
            old_to_clone[node] = Node(node.val)
            clone = old_to_clone[node]
            for neighbor in node.neighbors:
                clone.neighbors.append(dfs(neighbor))
            return clone

        dfs(node)
        return old_to_clone[node]