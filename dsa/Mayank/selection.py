l1 = [9,8,54,63,12,78,21]

def selection(l1):
    
    for i in range(len(l1)):
        min = i
        j = i+1
        while(j < len(l1)):
            if l1[j] < l1[min]:
                min = j
            j+=1
        l1[i],l1[min] = l1[min],l1[i]

    print(l1)

selection(l1)