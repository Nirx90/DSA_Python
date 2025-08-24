arr = [11,12,13,14,15,16,17]
item = 18
low = 0
high = len(arr)-1
def BinaySearch(low,high,arr,item):
   
    while(low<=high):
        mid = (low+high)//2
        if item == arr[mid]:
            return mid
        elif item > arr[mid]:
            low = mid+1
        else: 
            high = mid-1
    return -1

bs = BinaySearch(low,high,arr,item)

if bs == -1:
    print("element is not present")
else:
    print(f"element is present at {bs} index")

    
