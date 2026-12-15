class Solution(object):
    def findTheDifference(self, s, t):
        s=list(s)
        #t=list(t)
        for i in t:
            if i in s:
                s.remove(i)
            else:
                return i
        

        