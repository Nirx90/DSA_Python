class Solution(object):
    def canWinNim(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n%3==0:
            if n%2==0:
                return False
            else:
                return True
            
        rem = n%3
        que =  n - rem

        if que%2==0:
            pass
        print(rem,que)
        
        
so = Solution()
p = so.canWinNim(4)
print(p)