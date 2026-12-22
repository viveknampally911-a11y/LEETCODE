class Solution(object):
    def lemonadeChange(self, bills):
        f = 0  # count of $5 bills
        t = 0  # count of $10 bills

        for i in bills:
            if i == 5:
                f += 1
            elif i == 10:
                if f == 0:
                    return False
                f -= 1
                t += 1
            elif i == 20:
                if f > 0 and t > 0:
                    f -= 1
                    t -= 1
                elif f >= 3:
                    f -= 3
                else:
                    return False

        return True
