class Solution(object):
    def sortList(self, head):
        if not head or not head.next:
            return head

        # 1. Find the middle and split the list into two halves
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        mid = slow.next
        slow.next = None

        # 2. Recursively sort both halves
        left = self.sortList(head)
        right = self.sortList(mid)

        # 3. Merge the two sorted halves
        return self.merge(left, right)

    def merge(self, l1, l2):
        d = ListNode(0)
        curr = d
        while l1 and l2:
            if l1.val < l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next
        curr.next = l1 or l2
        return d.next
