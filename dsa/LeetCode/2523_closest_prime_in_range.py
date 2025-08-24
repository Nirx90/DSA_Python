class Solution(object):
    def closestPrimes(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: List[int]
        """
        sm = left
        bg = right
        for i in range(left,right):
            flag = True
            for j in range(2,i):
                if i%j==0:
                    flag = False

            if flag and i>sm:
                sm = i
                break

        for i in range(right,left,-1):
            flag = True
            for j in range(2,i):
                if i%j==0:
                    flag = False

            if flag and i<bg and i>sm:
                bg = i

        if sm == bg :
            return [-1,-1]
        return [sm,bg]

so = Solution()
p = so.closestPrimes(10,19)
print(p)