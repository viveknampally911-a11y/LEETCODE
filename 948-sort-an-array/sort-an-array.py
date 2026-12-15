class Solution(object):
    def sortArray(self, nums):
        def mergesort(nums):
            if len(nums) <= 1:
                return nums
            
            m = len(nums) // 2
            l = mergesort(nums[:m])
            r = mergesort(nums[m:])
            
            i = 0
            j = 0
            res = []
            
            while i < len(l) and j < len(r):
                if l[i] < r[j]:
                    res.append(l[i])
                    i += 1
                else:
                    res.append(r[j])
                    j += 1
                    
            res.extend(l[i:])
            res.extend(r[j:])
            return res
            
        return mergesort(nums)
