class Solution(object):
    def rotateRight(self, head, k):
        # 1. Handle empty or single-node lists
        if not head or not head.next or k == 0:
            return head
        
        # 2. Find the length and reach the current tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1
        
        # 3. Reduce k using modulo; if 0, no rotation needed
        k = k % length
        if k == 0:
            return head
        
        # 4. Make it a circle, then find the new tail (length - k steps)
        tail.next = head
        steps_to_new_tail = length - k
        new_tail = tail
        
        for _ in range(steps_to_new_tail):
            new_tail = new_tail.next
            
        # 5. Set the new head and break the circle
        new_head = new_tail.next
        new_tail.next = None
        
        return new_head
