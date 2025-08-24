def devide(mylist, low, high):

    if high>=low:
        return

    mid = high +(low - high)/2
    devide(myList, low, mid)
    devide(myList, mid+1, high)
    merge_list(mylist, low, mid, high)


def merge_list(mylist, low,mid, high):
    mrgar = []
    idx1 = low
    idx2 = high
    k = 0

    while(idx1 <= mid and idx2 <= high):
        if myList[idx1] < myList[idx2]:
            mrgar[k] = myList[idx1]
            k+=1 
            idx1+=1
        else:
            mrgar[k] = myList[idx2]
            k+=1
            idx2+=1

    while(idx1 <= mid):
        mrgar[k] = myList[idx1]
        k+=1 
        idx1+=1

    while(idx2 <= high):
        mrgar[k] = myList[idx2]
        k+=1
        idx2+=1

    for j,i in range(len(mrgar)) and j in range(low,len(mrgar)):
        mylist[j] = mrgar[i]

myList = [9,8,7,6,5,4,3,2,1]

devide(myList, 0, len(myList))
print(myList)
