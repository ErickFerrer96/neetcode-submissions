# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        if root is None:
            return []

        cola = [root]
        result = []

        while cola:
            size = len(cola)
            level = []
            for _ in range(size):
                node = cola.pop(0)
                level.append(node.val)
                if node.left:
                    cola.append(node.left)
                if node.right:
                    cola.append(node.right)

            result.append(level[-1])

        return result
        