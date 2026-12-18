# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def rightSideView(self, root):
        if root is None:
            return []
        result=[]
        q=[root]
        while q:
            s=len(q)
            lev=[]
            for i in range(s):
                curr=q.pop(0)
                lev.append(curr.val)
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
            result.append(lev[-1])
        return result
        