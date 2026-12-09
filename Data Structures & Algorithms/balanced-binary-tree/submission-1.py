# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True

        def get_height(node):
            nonlocal balanced
            if not node:
                return 0
            
            left_height = get_height(node.left)
            right_height = get_height(node.right)
            height_diff = abs(left_height - right_height)

            if height_diff > 1:
                balanced = False
            return 1 + max(right_height, left_height)

        get_height(root)
        return balanced

            
        