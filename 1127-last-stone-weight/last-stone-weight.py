class Solution(object):
    def lastStoneWeight(self, stones):
        while len(stones) > 1:
            f = 0
            s = 0
            for i in stones:
                if i >= f:
                    s = f
                    f = i
                elif i > s:
                    s = i
            
            stones.remove(f)
            stones.remove(s)
            
            if f != s:
                stones.append(f - s)
                
        return stones[0] if stones else 0
