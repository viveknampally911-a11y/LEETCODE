# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        d=ListNode(0)
        h=d
        s=0
        dg=0
        c=0
        while l1 or l2 or c:
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            s=v1 + v2 + c
            dg=s%10
            c=s//10

            nn=ListNode(dg)
            h.next=nn
            h=nn
            if l1:
                l1=l1.next
            if l2:
                l2=l2.next
        return d.next

