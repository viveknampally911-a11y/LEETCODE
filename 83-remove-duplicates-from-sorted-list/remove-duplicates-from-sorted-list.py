class Solution(object):
    def deleteDuplicates(self, head):
        t = head
        while t and t.next:
            if t.val == t.next.val:
                t.next = t.next.next
            else:
                t = t.next
        return head
