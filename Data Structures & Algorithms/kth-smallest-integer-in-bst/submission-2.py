# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:


        positions = defaultdict(int)
        next_pos = 1
        stack = [root]

        while stack:
            node = stack[-1]
            res = node.val

            if not node.left:
                positions[node] = next_pos
                next_pos += 1
                stack.pop()
                if node.right:
                    stack.append(node.right)
            elif node.left and not positions[node.left]:
                stack.append(node.left)
            else:
                positions[node] = next_pos
                next_pos += 1
                stack.pop()
                if node.right:
                    stack.append(node.right)

            if k + 1 == next_pos:
                return res

            

        