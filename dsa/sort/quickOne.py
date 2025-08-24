def quickSort(ar,low,high):
    if (low < high):
        pi = low
        i = low
        j = high
        while( i < j):
            while(ar[i] <= ar[pi] and i< low):
                i += 1
            while(ar[j] > ar[pi]):
                j -= 1

            if(i < j):
                ar[i],ar[j] = ar[j],ar[i]

        ar[pi],ar[j] = ar[j],ar[pi]
        quickSort(ar,low,j-1)
        quickSort(ar,j+1,high)

ar = [11,15,8,13,20,4,3,5,6,9,18,12]
quickSort(ar,0,len(ar)-1)

print(ar)