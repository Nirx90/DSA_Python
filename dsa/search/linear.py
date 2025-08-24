# list1 = [11,21,45,38,75,22]
list1 = list(range(1,100000))
def linearSearch(item,list1):
    for i in range(len(list1)):
        if list1[i]==item:
            return i+1


    return -1

            
# item = int(input("enter item"))
item = 22222222
ls = linearSearch(item,list1)


if ls == -1:
    print("element is not present")
else:
    print(f"element is present at {ls} index")