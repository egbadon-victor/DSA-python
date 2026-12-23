# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        max_path_sum = float('-inf')

        def dfs(node):
            nonlocal max_path_sum
            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)

            max_s = max(left + node.val, right + node.val, node.val)
            max_path_sum = max(max_s, max_path_sum, node.val+left+right)

            return max_s

        dfs(root)
        return max_path_sum
        