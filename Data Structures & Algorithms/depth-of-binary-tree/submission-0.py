# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        if not root:
            return 0
        seen = set([root])
        stk = deque([root])
        mx = 1

        while stk:
            node = stk[-1]
            if node.left and node.left not in seen:
                stk.append(node.left)
                seen.add(node.left)
            elif node.right and node.right not in seen:
                stk.append(node.right)
                seen.add(node.right)
            else:
                stk.pop()
            mx = max(len(stk), mx)
        
        return mx


        