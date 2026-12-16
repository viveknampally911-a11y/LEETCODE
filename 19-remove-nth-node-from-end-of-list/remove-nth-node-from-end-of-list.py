class Solution(object):
    def removeNthFromEnd(self, head, n):
        d = ListNode(0, head)
        t = d
        p = d
        
        for _ in range(n):
            t = t.next
            
        while t.next:
            t = t.next
            p = p.next
            
        p.next = p.next.next
        return d.next
