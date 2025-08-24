arr1 = [11,12,13,14,15]
arr2 = [21,22,23,24,25]

def length(arr1):
    length = 0
    for i in arr1:
        length+=1
    return length

lg = length(arr1)


arr3 = []
arr4 = []

for i in range(lg*2):
    if i < lg:
        arr3.append(arr1[i])
    else:
        arr3.append(arr2[i-lg])

print("arr3 :",arr3)


for i in range(lg*2):
    if i < lg:
        arr4.append(arr2[i])
    else:
        arr4.append(arr1[i-lg])

print("arr4 :",arr4)

arr5 = []

j=0
k=0
for i in range(lg*2):
    if i%2 == 0:
        arr5.append(arr1[j])
        j+=1
    elif i%2 !=0:
        arr5.append(arr2[k])
        k+=1
    
    
print("arr5 :",arr5)


arr6 = list(range(1,11))


lst1 = [11,12,13,14,15]
lst2 = [21,22,23,24,25]
print('lst1:',lst1)
print('lst2:',lst2)

def len_vagar(farvu):
    count = 0
    for i in farvu:
        count += 1
    return count
print(len_vagar)


# print('lst3')
# lst3 = []
# for i in range(len_vagar(lst1)):
# 	lst3.append(lst1[i])
# 	if lst1[i] == lst1[-1]:
# 		for i in range( len_vagar( lst2 ) ):
# 			lst3.append( lst2[ i ] )
# print(lst3)

print('lst3')
lst3 = []
for i in range(len_vagar(lst1)):
    lst3[len_vagar(lst3):] = [lst1[i]]
if lst3[-1] == lst1[-1]:
    for i in range(len_vagar(lst2)):
        lst3[len_vagar(lst3):] = [lst2[i]]
print(lst3)


print('lst4')
lst4 = []
for i in range(len_vagar(lst2)):
    lst4[len_vagar(lst4):] = [lst2[i]]
if lst4[-1] == lst2[-1]:
    for i in range(len_vagar(lst1)):
        lst4[len_vagar(lst4):] = [lst1[i]]
print(lst4)