# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        t = head
        op = []
        while t:
            op.append(t.val)
            t = t.next
        return op == op[::-1]

        