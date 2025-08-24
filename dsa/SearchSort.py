arr = [56,22,15,42,13,89,45,8]
item = 42

def selection(arr):
    for i in range(len(arr)):
        for j in range(i+1,len(arr)):
            if arr[i] > arr[j]:
                arr[i],arr[j] = arr[j],arr[i]

    return arr

low = 0
high = len(arr)-1
def search(sc,item,low,high):

    position = 0
    while(low<=high):
        mid = (low+high)//2
        if item == sc[mid]:
            position = mid
            return mid
        elif item > sc[mid]:
            low = mid+1
        else: 
            high = mid-1

    if position == 0:
        return -1
    

sc = selection(arr)
ss = search(sc,item,low,high)

if ss == -1:
    print(f"element {item} is not present")
else:
    print(f"element {item} is present at {ss} index")