# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best = 0
        def helper(node):
            nonlocal best 
            if node is None:
                return 0
            left_height = helper(node.left)
            right_height = helper(node.right)

            best = max(best, left_height + right_height)
            return 1 + max(left_height, right_height)
        helper(root)
        return best