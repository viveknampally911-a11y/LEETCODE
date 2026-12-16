# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeElements(self, head, val):
        res=ListNode()
        res.next=head
        t=res
        c=head
        while c:
            if c.val==val:
                while c and c.val==val:
                    c=c.next
                t.next=c
            if t and c:
                t=t.next  
                c=c.next
        return res.next      