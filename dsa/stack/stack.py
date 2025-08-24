arr = []

def push(n):
    arr.append(n)

def pop():
    k = arr.pop()
    return k

push(5)
push(9)
push(8)
push(10)
push(56)
push(75)
pop()
print(arr)