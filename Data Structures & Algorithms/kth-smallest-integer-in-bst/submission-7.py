# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        #Morris traversal

        curr = root

        while curr:
            if not curr.left:
                k -= 1
                if k == 0:
                    return curr.val
                curr = curr.right
            else:
                back = curr.left
                while back.right and back.right != curr:
                    back = back.right
                
                if back.right is curr:
                    back.right = None
                    k -= 1
                    if k == 0:
                        return curr.val
                    curr = curr.right
                else:
                    back.right = curr
                    curr = curr.left


            

        