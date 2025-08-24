nl=[1,2,3,4,5]
nl = [7,9,6,6,8,7,3,0,9,5]
k=5
print(nl[k-1],nl[len(nl)-k])
nl[k-1],nl[len(nl)-k] = nl[len(nl)-k],nl[k-1]
print(nl)