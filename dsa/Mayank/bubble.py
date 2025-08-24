l1 = [9,8,54,63,12,78,21]

def bubbleSort(l1):
    for i in range(len(l1)):
        for j in range(len(l1)-1-i):
            if l1[j] > l1[j+1]:
                l1[j],l1[j+1] = l1[j+1],l1[j]


bb = bubbleSort(l1)
print(l1)
