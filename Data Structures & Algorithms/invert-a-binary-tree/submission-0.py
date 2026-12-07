# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        stk = [root]

        def swap_children(node):
            if not node:
                return
            node.left, node.right = node.right, node.left

        while len(stk):
            node = stk.pop()
            swap_children(node)
            if node:
                stk.append(node.left)
                stk.append(node.right)

        return root
        