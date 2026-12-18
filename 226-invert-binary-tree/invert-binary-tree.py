# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def invertTree(self, root):
        temp=0
        if root is None:
            return

        #if root.left or root.right:
         #   temp=root.left
          #  root.left=root.right
           # root.right=temp

        root.left,root.right=root.right,root.left
        
        left=self.invertTree(root.left)
        right=self.invertTree(root.right)
        return root

        