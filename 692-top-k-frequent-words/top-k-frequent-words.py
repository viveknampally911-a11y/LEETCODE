class Solution(object):
    def topKFrequent(self, words, k):
        hm=Counter(words)
        heap=[]
        for e,v in hm.items():
            heapq.heappush(heap,(-v,e))
        res=[]
        for i in range(k):
            v,e=heapq.heappop(heap)
            res.append(e)
        return res
        