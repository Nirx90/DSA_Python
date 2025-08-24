def closestPrime(x):
    if x==0 or x==1:
        return 2
    
    max , min = 0,0
    for i in range(x,2,-1):
        flag = True
        for j in range(2,i):
            if i%j==0:
                flag = False
    
        if flag == True and i<x:
            min = i
            break

    for i in range(x,x*2):
        flag = True
        for j in range(2,i):
            if i%j==0:
                flag = False
    
        if flag == True and i>x:
            max = i
            break

    tmin = x-min
    tmax = max-x
    return max if tmax<tmin else min
    
p = closestPrime(8)
print(p)