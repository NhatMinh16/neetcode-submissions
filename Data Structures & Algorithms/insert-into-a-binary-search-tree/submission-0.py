# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def insert(node, data):
            if node is None:
                return TreeNode(data)
            else:
                if data < node.val:
                    node.left = insert(node.left, data)
                elif data > node.val:
                    node.right = insert(node.right, data)
            return node
        return insert(root, val)
            
            