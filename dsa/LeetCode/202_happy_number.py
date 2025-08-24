class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n == 1 or n==7:
            return True
        while(n>1):
            res = 0
            while(n>0):
                res += (n%10)**2
                n=n//10

            n = res
            print(res)
        return True if n==1 else False
    
so = Solution()
p = so.isHappy(3)
print(p)