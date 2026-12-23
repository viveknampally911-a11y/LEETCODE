class Solution:
    def myPow(self, x, n):
        neg = n < 0
        n = abs(n)
        result = 1.0
        
        while n > 0:
            if n % 2 == 1:
                result *= x
            x *= x
            n //= 2
            
        return 1.0 / result if neg else result
