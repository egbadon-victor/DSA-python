# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        queue = deque([root])

        def swap_children(node):
            if not node:
                return
            node.left, node.right = node.right, node.left

        while queue:
            node = queue.popleft()
            swap_children(node)
            if node:
                queue.append(node.left)
                queue.append(node.right)

        return root
        