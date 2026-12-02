"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # create copy of list
        old_to_new = {None: None} # mapping original nodes to their copies

        # populate it once
        cur = head
        while cur:
            old_to_new[cur] = Node(cur.val)
            cur = cur.next
        
        cur = head

        while cur:
            clone = old_to_new[cur]
            clone.next = old_to_new[cur.next]
            clone.random = old_to_new[cur.random]
            cur = cur.next
        
        return old_to_new[head]