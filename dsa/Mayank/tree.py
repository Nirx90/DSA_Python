class Node():
    def __init__(self,val):
        self.left = None
        self.right = None
        self.val = val

class bst():
    def __init__(self):
        self.root = None

    def insert(self,val):
        if self.root == None:
            self.root = Node(val)
            return
        
        temp = self.root

        while(temp is not None):
            if val > temp.val:
                parent = temp
                temp = temp.right

            else:
                parent = temp
                temp = temp.right

        if val < parent.val:
            parent.left = Node(val)
        elif val > parent.val:
            parent.right = Node(val)

    def printCall(self):
        self.printTree(self.root)
    def printTree(self,temp):
        if temp.left is not None:
            self.printTree(temp.left)
        print(temp.val,end=" ")
        if temp.right is not None:
            self.printTree(temp.right)


bt = bst()
l1 = [8,5,64,7,9,21,6]

for i in l1:
    bt.insert(i)

bt.printCall()