# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True
        def dfs(node):
            nonlocal balanced
            if not node:
                return 0
            left_height, right_height = dfs(node.left), dfs(node.right)
            if balanced:
                balanced = abs(left_height - right_height) <= 1
            return 1 + max(left_height, right_height)
        dfs(root)
        return balanced