class Solution(object):
    def kthSmallest(self, root, k):
        op = []
        
        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            op.append(node.val)
            inorder(node.right)
            
        inorder(root)
        return op[k - 1]
