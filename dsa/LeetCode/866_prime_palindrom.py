class Solution:
    def prime(self,pr):
        if pr<10:
            return True
        n=pr
        res = 0
        while(n>0):
            res = res * 10 + n%10
            n = n//10

        if pr == res:
            return True
            

    def primePalindrome(self, n: int) -> int:
        for i in range(n,n*n):
            flag = True
            for j in range(2,i):
                if i%j==0:
                    flag = False

            if flag:
                c = self.prime(i)
                if c and i>n:
                    return i
                
so = Solution()
p = so.primePalindrome(1215122)
print(p)
        