# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def kthSmallest(self, root, k):
       st=[]
       cur=root
       while cur or st:
        while cur:
            st.append(cur)
            cur=cur.left
        
        cur=st.pop()
        k-=1
        if k==0:
            return cur.val
        if cur.right:
            cur=cur.right
        else:
            cur=None