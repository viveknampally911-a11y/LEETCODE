# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def getDecimalValue(self, head):
        ans = 0
        t = head
        while t:
            ans = ans * 2 + t.val
            t = t.next
        return ans

        