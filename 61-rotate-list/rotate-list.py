# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        if not head or not head.next:
            return head
        
        a = head
        c = 0
        while a:
            c += 1
            a = a.next
        b = k % c
        
        for i in range(b):
            prev = None
            t = head
            while t.next != None:
                prev = t
                t = t.next
            prev.next = None
            t.next = head
            head = t
            
        return head
