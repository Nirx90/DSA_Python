arr = [1,2,3,4,5,6,7,8,9,10]

item = 5
low = 0
high = len(arr)-1
def BinaryRecurrsion(low,high):
    
    mid = (low+high)//2
    if low<=high:
        if item == arr[mid]:
            return mid
        elif item > arr[mid]:
            low = mid + 1
            return BinaryRecurrsion(low,high)
        else:
            high = mid - 1
            return BinaryRecurrsion(low,high)
    else:
        return -1

br = BinaryRecurrsion(low,high)

if br == -1:
    print("element is not present")
else:
    print(f"element is present at {br} index")



