li1 = []
num = 1234
a=num
while(a>0):
    c = int(a%10)
    li1.append(c)
    a = int(a/10)

for i in range(len(li1)):
    for j in range(i+1,len(li1)):
        if(li1[i]==li1[j]):
            print("yes")
            break

print(li1)

# # num1 = int(input('Enter Numebr: '))
# num1 = 1234562
# # x = '2'
# # y = '2'
# # print(x == y)
# lambai = len(str(num1))
# # print(lambai)
# # print(str(num1)[2])
# khaali = []
# for i in range(lambai):
# 	# khaali.append(str(num1)[i])
# 	if str(num1)[i] in khaali:
# 		khaali.append( str( num1 )[ i ] )
# 		print('Yes')
# 	else:
# 		khaali.append( str( num1 )[ i ] )
# 		# pass
# print(khaali)