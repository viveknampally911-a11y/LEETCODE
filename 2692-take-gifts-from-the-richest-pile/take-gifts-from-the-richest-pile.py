import heapq
from math import floor, sqrt

class Solution(object):
    def pickGifts(self, gifts, k):
        gifts = [-i for i in gifts]
        heapq.heapify(gifts)
        
        for _ in range(k):
            temp = -heapq.heappop(gifts)
            heapq.heappush(gifts, -floor(sqrt(temp)))
            
        return -int(sum(gifts))
