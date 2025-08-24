def mySqrt(x):
        """
        :type x: int
        :rtype: int
        """
        l1 = list(range(x))
        print(l1)
        binary(l1)
        for i in range(1,x):
            if i*i > x:
                return i-1
            if i*i >= x:
                return i

def binary(l1):
    mid = len(l1)//2
    if l1[mid] > 2 :
        pass
         

mySqrt(5)