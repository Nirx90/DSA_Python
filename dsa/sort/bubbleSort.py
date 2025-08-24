# list1 = [8,6,1,4,5,3,7,2]
list1 = [1,2,3,4,5,6,7,8,9,10]
# list1 = [10,9,8,7,6,5,4,3,2,1]
# list1 = [ i*2 for i in range(10000+1,20+1,-1)]


# for worst case for loop wil run 45 times for 10 element [10,9,8,7,6,5,4,3,2,1] 
# for best case for loop wil run 9 times for 10 element [1,2,3,4,5,6,7,8,9,10]

def BubbleSort(list1):
    n = len(list1)
    count = 0
    for i in range(1,n):
        flag = True
        for j in range(n-i):
            count+=1
            # print(list1)
            if list1[j]>list1[j+1]:
                list1[j+1],list1[j]=list1[j],list1[j+1]
                flag = False
        # print(list1)
        if flag is True:
            break 
    print("count is ",count)           
        
    return list1

bs = BubbleSort(list1)
print(bs)
    