# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_mp = {x:i for i,x in enumerate(inorder)}


        def getRootNode(preidx, l,r):
            if l >= r:
                return None
            nonlocal preorder
            
            curr = preorder[preidx]
            m = inorder_mp[curr]
            left_size = m-l
            leftNode = getRootNode(1+preidx,l,m)
            rightNode = getRootNode(1+preidx+left_size,m+1,r)

            return  TreeNode(curr, leftNode, rightNode)
        
        return getRootNode(0,0,len(inorder) )

        