# l1 = [7,4,1,5,2,3]
# l1 = [1,2,3,8,6,7]

# l1 = [1,2,3,4,5,6,7,8,9,10]
l1 = [10,9,8,7,6,5,4,3,2,1]
# for worst case for loop wil run 45 times for 10 element [10,9,8,7,6,5,4,3,2,1] 
# for best case for loop wil run 9 times for 10 element [1,2,3,4,5,6,7,8,9,10]

def insertion(l1):
    count = 0
    for i in range(1,len(l1)):
        # count +=1
        temp = l1[i]

        j = i-1
        while(j>=0 and temp<l1[j]):
            count +=1
            l1[j+1] = l1[j]
            j-=1
        # print(l1)

        l1[j+1]=temp
        # print(l1)

    print("count is ",count)           

    return l1
print(insertion(l1))    