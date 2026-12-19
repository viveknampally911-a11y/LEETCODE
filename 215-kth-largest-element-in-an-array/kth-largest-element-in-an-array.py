class Solution(object):
    def findKthLargest(self, nums, k):
        num=sorted(nums)
        return num[-k]