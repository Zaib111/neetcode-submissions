# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        q = deque()
        q.append(root)
        while q:
            rightmost = None
            rightmost_val = None
            for _ in range(len(q)):
                rightmost = q.popleft()
                if rightmost:
                    rightmost_val = rightmost.val
                    q.append(rightmost.left)
                    q.append(rightmost.right)
            if rightmost_val: res.append(rightmost_val)
        return res
