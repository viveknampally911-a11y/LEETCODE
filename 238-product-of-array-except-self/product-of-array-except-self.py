class Solution(object):
    def productExceptSelf(self, nums):
        p=1
        s=1
        pf=[1]
        sf=[]
        op=[]
        for i in range(1,len(nums)):
            p*=nums[i-1]
            pf.append(p)
        
        for j in range(len(nums)-1,-1,-1):
            sf.append(s)
            s*=nums[j]
        
        sf.reverse()

        for l,m in zip(sf,pf):
            op.append(l*m)
        
        return op