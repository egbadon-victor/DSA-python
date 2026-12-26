# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ''

        res = []
        q = deque([root])

        while q:
            node = q.popleft()

            if node:
                res.append(str(node.val))
                q.append(node.left)
                q.append(node.right)
            else:
                res.append('N')
        
        return ','.join(res)
                


        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        vals = data.split(',')
        root = TreeNode(int(vals[0]))
        child_index = 1
        q = deque([root])

        while child_index < len(vals):
            node = q.popleft()

            if vals[child_index] != 'N':
                node.left = TreeNode(int(vals[child_index]))
                q.append(node.left)
            child_index += 1

            if vals[child_index] != 'N':
                node.right = TreeNode(int(vals[child_index]))
                q.append(node.right)
            child_index += 1
        
        return root
