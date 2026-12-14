# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        def dfs(root):
            stack = [root]
            seen = set([root])
            logs = []
            mp = {
                p:[],
                q:[]
            }

            while stack:
                node = stack[-1]
                left = node.left
                right = node.right

                if node is p:
                    mp[p] = list(stack)
                if node is q:
                    mp[q] = list(stack)

                if left and left not in seen:
                    stack.append(left)
                    seen.add(left)
                    continue
                elif right and right not in seen:
                    stack.append(right)
                    seen.add(right)
                    continue
                else:
                    stack.pop()
            return mp
        res = root
        mp = dfs(root)

        for x,y in zip(*mp.values()):
            if x.val == y.val:
                res = x
        
        return res



        