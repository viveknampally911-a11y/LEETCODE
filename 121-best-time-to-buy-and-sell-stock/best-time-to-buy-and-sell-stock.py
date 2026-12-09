class Solution(object):
    def maxProfit(self, prices):
        min_pri=prices[0]
        max_pro=0 
        for i in range(1,len(prices)):
            min_pri=min(prices[i],min_pri)
            max_pro=max(prices[i]-min_pri,max_pro)
        return max_pro