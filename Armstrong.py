def Armstrong(num):
    a = num
    len = 0
    
    while(a>0):
        a= a/10
        len += 1
     
    print(len)
    b = num
    k = 0
    while(b!=0):
        c = int(b%10)
        k += c**len
        b = b/10

    # print(k)

Armstrong(153)