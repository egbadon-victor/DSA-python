# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        seen = set()
        next_pos = 1
        stack = [root]

        while stack:
            node = stack[-1]
            res = node.val

            if node.left and node.left not in seen:
                stack.append(node.left)
                continue
            else:
                seen.add(node)
                next_pos += 1
                stack.pop()

            if k + 1 == next_pos:
                return res

            if node.right:
                stack.append(node.right)

            

        