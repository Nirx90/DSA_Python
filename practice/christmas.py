n=5
for i in range(n):
    for j in range(n,i,-1):
        print(" ",end=" ")

    for k in range(i*2-1):
        print("*",end=" ")

    
    print()

t=2
for i in range(t):
    for k in range(n*2-1):
        if(k>=3 and k<=5):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()