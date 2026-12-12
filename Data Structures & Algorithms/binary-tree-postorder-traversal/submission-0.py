# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []

        def postorderResult(node):
            if node is None:
                return
            postorderResult(node.left)
            postorderResult(node.right)
            res.append(node.val)
        postorderResult(root)
        return res