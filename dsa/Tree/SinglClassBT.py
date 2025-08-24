class Node():
    def __init__(self,val=None,left = None,right = None):
        self.val = val
        self.left = left
        self.right = right

    def insert(self,refroot,val):
        if refroot.val:
            if val < refroot.val:
                self.insert(refroot.left,val)
            else:
                self.insert(refroot.right,val)
        return refroot
    
    def preOrder(self):
        print(self.val,end=" ")
        if self.left:
            self.left.preOrder()
        if self.right is not None:
            self.right.preOrder()

    def postOrder(self):
        if self.left is not None:
            self.left.postOrder()
        if self.right is not None:
            self.right.postOrder()
        print(self.val,end = " ")

    def InOrder(self):
        if self.left is not None:
            self.left.InOrder()
        print(self.val,end = " ")
        if self.right is not None:
            self.right.InOrder()

l1 = [7,3,5,8,9,2,10,1,11]

bt = Node()
root = Node(22)
for i in l1:
    bt.insert(i)