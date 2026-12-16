class Solution(object):
    def minimumPairRemoval(self, nums):
        ops = 0
        
        while True:
            is_sorted = True
            min_sum = float('inf')
            min_idx = 0
            
            for i in range(len(nums) - 1):
                if nums[i] > nums[i + 1]:
                    is_sorted = False
                
                curr_sum = nums[i] + nums[i + 1]
                if curr_sum < min_sum:
                    min_sum = curr_sum
                    min_idx = i
            
            if is_sorted:
                return ops
            
            nums[min_idx] = min_sum
            nums.pop(min_idx + 1)
            ops += 1
