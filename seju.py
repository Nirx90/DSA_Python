for i in range(5):
    for s in range(5):
        if(i==0 or i==2 or i==4):
            print("S",end=" ")
        elif(i==1 and s==0):
            print("S",end=" ")
        elif(i==4 and s==4):
            print("S",end=" ")
        elif(i==3 and s==4):
            print("S",end=" ")
        else:
            print(" ",end=" ")

    for space in range(2):
        print(" ",end="")

    for e in range(5):
        if(i==0 or i==2 or i==4):
            print("E",end=" ")
        elif(e==0):
            print("E",end=" ")
        else:
            print(" ",end=" ")
    
    for space in range(2):
        print(" ",end="")

    for j in range(5):
        if(j==4 or i==4):
            print("J",end=" ")
        else:
            print(" ",end=" ")

    for space in range(2):
        print(" ",end="")
    
    for u in range(5):
        if(i<=3):
            if (u==0 or u==4):
                print("U",end=" ")
            else:
                print(" ",end=" ")
        elif(i==4 and u>=1 and u<=3):
            print("U",end=" ")
        else:
            print(" ",end=" ")

    for space in range(2):
        print(" ",end="")

    
    print()