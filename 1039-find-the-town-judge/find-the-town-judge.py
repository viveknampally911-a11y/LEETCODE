class Solution(object):
    def findJudge(self, n, trust):
        temp=[0]*(n+1)
        for s,d in trust:
            temp[s]-=1
            temp[d]+=1
        for i in range(1,n+1):
            if temp[i]==n-1:
                return i
        return -1