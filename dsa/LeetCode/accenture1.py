def nearestPrime(x):
    if x==0 or x==1:
        return 2
    
    for i in range(x,x*2):
        flag = True
        for j in range(2,i):
            if i%j==0:
                flag = False
    
        if flag == True and i>x:
            return i
    
p = nearestPrime(31)
print(p)