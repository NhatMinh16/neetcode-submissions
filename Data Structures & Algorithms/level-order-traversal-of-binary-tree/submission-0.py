# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        from collections import deque
        def bfs(node):
            if node is None:
                return []
            queue = deque([root])
            result = []

            while queue:
                length = len(queue)
                level = []
                for _ in range(length):
                    node = queue.popleft()
                    level.append(node.val)
                    if node.left is not None:
                        queue.append(node.left)
                    if node.right is not None:
                        queue.append(node.right)

                result.append(level)
            return result
        return bfs(root)