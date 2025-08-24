class Solution(object):
    def reverse(self, x):
        a = x
        if x<0:
           a =  x*-1
        k=0
        while(a>0):
            k = k*10+ int(a%10)
            a=int(a/10)
        if k<=-2**31 or k>=2**31-1:
            return 0
        if x<0:
            return k*-1
        return k 
    
so = Solution()
p = so.reverse()
print(p)