# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        d=ListNode()
        d.next=head
        if head.next is None:
            return None
        #if head.next.next is None:
        #    head=head.next
        #    return head
        t=d
        p=d
        c=0
        while c<n:
            t=t.next
            c+=1
        while t.next:
            t=t.next
            p=p.next
        p.next=p.next.next
        return d.next
            

        