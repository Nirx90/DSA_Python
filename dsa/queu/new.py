arr = []

def first_in(n):
    arr.insert(0,n)

def first_out():
    return arr.pop(0)

def last_in(n):
    arr.append(n)

def last_out():
    arr.pop()

