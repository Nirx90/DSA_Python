class Solution(object):
    def tribonacci(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n>37:
            return None
        a=0
        b=1
        c=1
        for i in range(n-2):
            d = a+b+c
            a=b
            b=c
            c=d

        return d
    
so = Solution()

print(so.tribonacci(25))