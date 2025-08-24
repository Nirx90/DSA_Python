import math

def fact1(str):

    my_str = 'AEIOU'
    
    ar = [c for c in str]

    count = len(ar)
    for i in range(len(ar)):
        if ar[i] in my_str:
            count -= 1
    
    p =  math.factorial(count)
    print(p)
fact1("CDF")