# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        def minValue(node):
            current = node
            while current.left is not None:
                current = current.left
            return current
        def delete(node, val):
            if not node:
                return None
            if val < node.val:
                node.left = delete(node.left, val)
            elif val > node.val:
                node.right = delete(node.right, val)
            else:
                if not node.left:
                    temp = node.right
                    node = None
                    return temp
                if not node.right:
                    temp = node.left
                    node = None
                    return temp
                node.val = minValue(node.right).val
                node.right = delete(node.right, node.val)
            return node
        return delete(root, key)
                