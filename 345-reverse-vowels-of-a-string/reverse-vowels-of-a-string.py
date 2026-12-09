class Solution(object):
    def reverseVowels(self, s):
        li=list(s)
        l=0
        r=len(s)-1
        while l<r:
            if li[l] in 'aeiouAEIOU':
                while li[r] not in 'aeiouAEIOU':
                    r-=1
                li[l],li[r]=li[r],li[l]
                r-=1
            l+=1
        return "".join(li)

        




        