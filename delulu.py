for i in range(5):
    for j in range(5):
        if(i==0 and j<3):
            print("D",end=" ")
        elif(j==0):
            print("D",end=" ")
        elif(i==4 and j<3):
            print("D",end=" ")
        elif(i>=1 and i<=3 and j==3):
            print("D",end=" ")
        else:
            print(" ",end=" ")

    for e in range(5):
        if(i==0 or i==2 or i==4):
            print("E",end=" ")
        elif(e==0):
            print("E",end=" ")
        else:
            print(" ",end=" ")
    
    for space in range(2):
        print(" ",end="")

    for l in range(4):
        if(l==0 or i==4):
            print("L",end=" ")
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

    for dl in range(4):
        if(dl==0 or i==4):
            print("L",end=" ")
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
    print()