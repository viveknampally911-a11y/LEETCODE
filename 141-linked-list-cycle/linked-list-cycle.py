# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def hasCycle(self, head):
        hs=set()
        t=head
        while t:
            if t in hs:
                return True
            hs.add(t)
            t=t.next
        return False
        