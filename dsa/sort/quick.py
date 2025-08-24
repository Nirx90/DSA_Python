def part(myList,low,high):
    pivot = myList[high]
    i = low -1
    for j in range(low,high):
        if(myList[j] <= pivot):
            i += 1
            myList[i] , myList[j] = myList[j] , myList[i]
    myList[i + 1] , myList[high] = myList[high] , myList[i+1]
    return i+1


def quickSort(myList , low , high):
    if low < high :
        pi = part(myList , low , high)
        quickSort(myList , low , pi - 1)
        quickSort(myList , pi + 1, high)

list1 = [45,12,23,11,52,78,58]
list1 = [ i*2 for i in range(10000+1,20+1,-1)]
n = len(list1)

quickSort(list1, 0 , n-1)

print(list1)


