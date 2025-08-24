def shellSort(arr):
    n = len(arr)
    mid = n//2
    while mid > 0:

        
        
        j = 0
        gap = mid
        
        while(gap < n):
            
            if arr[j] > arr[gap]:
                arr[j],arr[gap] = arr[gap],arr[j] 
            if j-gap >=0 and arr[j] < arr[j-gap]:
                print(arr[j],arr[j-gap])
                arr[j],arr[gap] = arr[gap],arr[j] 
            gap+=1
            j+=1
        mid = mid // (n//2)

    
    return arr



# arr = [11,33,22,44,77,2]
arr = [23,29,15,19,31,7,9,5,2]
print(shellSort(arr))