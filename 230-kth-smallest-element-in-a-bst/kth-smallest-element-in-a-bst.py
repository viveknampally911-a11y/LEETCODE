# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def kthSmallest(self, root, k):
        op = []
        
        def traverse(node):
            if node is None:
                return
            op.append(node.val)
            traverse(node.left)
            traverse(node.right)
            
        traverse(root)
        op.sort()
        return op[k - 1]
