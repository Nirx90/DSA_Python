# arr = [1,10,6,4,7,3,5,2]
# arr = [1,2,3,4,5,7,6,8]
# arr = [1,2,3,4,5,6,7,8,9,10]
arr = [10,9,8,7,6,5,4,3,2,1]
# arr = [ i*2 for i in range(20000+1,20+1,-1)]


# for worst case for loop wil run 45 times for 10 element [1,2,3,4,5,6,7,8,9,10 
# for best case for loop wil run 45 times for 10 element [10,9,8,7,6,5,4,3,2,1]

def selection(arr):
    n = len(arr)
    count = 0
    for i in range(n):
        min = i
        for j in range(i+1,n):
            count +=1
            if arr[j]<arr[min]:
                min = j
        
        arr[i],arr[min] = arr[min],arr[i]

    print("count is ",count)           
            
    return arr

sc = selection(arr)
print(sc)