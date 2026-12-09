# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        diameter = 0
        stack = [[root, False]]
        heights = {None: 0}

        while stack:
            node, visited = stack.pop()
             
            if not visited:
                stack.append([node, True])
                if node.left:
                    stack.append([node.left, False])
                if node.right:
                    stack.append([node.right, False])
            else:
                left_height = heights[node.left]
                right_height = heights[node.right]

                heights[node] = 1 + max(left_height, right_height)
                diameter = max(left_height + right_height, diameter)


        return diameter


        