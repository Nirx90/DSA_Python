class Node(object):
    def __init__(self,val,left = None,right = None):
        self.val = val
        self.left = left
        self.right = right

class BiniarySearchTree():
    def __init__(self):
        self.root = None

    def inOrder(self):
        self.CallinOrder(self.root)

    def CallinOrder(self,temp):
        if temp is not None:
            self.CallinOrder(temp.left)
            print(temp.val,end=" ")
            self.CallinOrder(temp.right)

    def insert(self,val):
        self.root = self.Callinsert(self.root,val)

    def Callinsert(self,refroot,val):
        if refroot is None:
            return Node(val)
        if val<refroot.val:
            refroot.left = self.Callinsert(refroot.left,val)
        if val>refroot.val:
            refroot.right = self.Callinsert(refroot.right,val)
        return refroot
    
    def delete(self,refroot,val):
        if refroot is None:
            return None
        if val<refroot.val:
            refroot.left = self.Callinsert(refroot.left,val)
        if val>refroot.val:
            refroot.right = self.Callinsert(refroot.right,val)
        else:
            pass
        

l1 = [56,23,4,78,45,12,34]
bt = BiniarySearchTree()
for i in l1:
    bt.insert(i)

bt.inOrder()
print()
print("root val : ",bt.root.val)

