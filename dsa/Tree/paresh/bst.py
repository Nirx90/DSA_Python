class Node(object):
    def __init__(self,val,left = None,right = None):
        self.val = val
        self.left = left
        self.right = right

def inOrder(temp):
    if temp is not None:
        inOrder(temp.left)
        print(temp.val,end=" ")
        inOrder(temp.right)

def insert(refroot,val):
    if refroot is None:
        return Node(val)
    if val<refroot.val:
        refroot.left = insert(refroot.left,val)
    if val>refroot.val:
        refroot.right = insert(refroot.right,val)
    return refroot

def minNode(refroot):
    current = refroot
    while(current.left is not None):
        current = current.left
    return current.val
def deleteNode(refroot, val):
    if refroot is None:
        return refroot
    if val < refroot.val:
        refroot.left = deleteNode(refroot.left, val)
    elif(val > refroot.val):
        refroot.right = deleteNode(refroot.right, val)
    else:
        if refroot.left is None:
            temp = refroot.right
            refroot = None
            return temp
        elif refroot.right is None:
            temp = refroot.left
            refroot = None
            return temp
        refroot.val = minNode(refroot.right)
        refroot.right = deleteNode(refroot.right, temp.val)
    return refroot

l1 = [56,23,4,78,45,12]
root = None
root = insert(root,34)
for i in l1:
    insert(root,i)

inOrder(root)
print()
deleteNode(root,45)
inOrder(root)
print()
print("root val",root.val)

