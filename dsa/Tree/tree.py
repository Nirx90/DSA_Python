class Node(object):
    def __init__(self,val,left = None,right = None):
        self.val = val
        self.left = left
        self.right = right


class BST(object):
    def __init__(self):
        self.root = None

    def insert(self,data):
        temp = self.root
        if temp is None:
            self.root = Node(data)
            return
        
        while(temp is not None):
            if data < temp.val:
                ref = temp
                temp = temp.left
            else:
                ref = temp
                temp = temp.right

        if data < ref.val:
            ref.left = Node(data)
        elif data > ref.val:
            ref.right = Node(data)
    
    # def singleDelete(self,refroot):
    #     temp = refroot
    #     ref = temp
    #     while(temp.right is not None):
    #         ref = temp
    #         temp = temp.right

    #     if temp.left == None and temp.right == None:
    #         ref.right = None
    #     else:
    #         ref.right = temp.left
    #     return temp.val

    # def delete(self,data):
    #     temp = self.root
    #     if temp == None or temp.left == None or temp.right==None:
    #         return
    #     while(temp is not None):
    #         if temp.val == data:
    #             break
    #         if data < temp.val:
    #             ref = temp
    #             temp = temp.left
    #         else:
    #             ref = temp
    #             temp = temp.right
        
    #     if temp is None:
    #         return None

    #     if temp.left == None and temp.right == None:
    #         if data<ref.val:
    #             ref.left = None
    #         else:
    #             ref.right = None
    #         return

    #     elif temp.right == None or temp.left == None:
    #         if data > ref.val:
    #             ref.right = temp.left
    #         else:
    #             ref.left = temp.right
    #         return
        
    #     else:
    #         if temp.left.right == None:
    #             temp.val = temp.left.val
    #             temp.left = temp.left.left
                
    #             return
    #         temp.val = self.singleDelete(temp.left)

    def minNode(self,refroot):
        current = refroot
        while(current.left is not None):
            current = current.left
        return current.val

    def delete(self,data):
        refroot = self.root
        while(refroot is not None):
            if refroot.val == data:
                break
            if data < refroot.val:
                upref = refroot
                refroot = refroot.left
            else:
                upref = refroot
                refroot = refroot.right
        
        if refroot is None:
            return None

        if refroot.left is None:
            upref.left = refroot.right
            refroot = None
            return 
        elif refroot.right is None:
            upref.right = refroot.left
            refroot = None
            return 
        
        refroot.val = self.minNode(refroot.right)
        self.deleteOne(refroot.right, refroot.val)

    def search(self,element):
        temp = self.root
        while(temp is not None):
            if temp.val == element:
                return temp.val
            if element < temp.val:
                temp = temp.left
            else:
                temp = temp.right
        return None

    def preOrder(self):
        self.callpreOrder(self.root)

    def InOrder(self):
        self.callInOrder(self.root)

    def postOrder(self):
        self.callpostOrder(self.root)

    def callpreOrder(self,temp):
        print(temp.val,end=" ")
        if temp.left is not None:
            self.callpreOrder(temp.left)
        if temp.right is not None:
            self.callpreOrder(temp.right)

    def callpostOrder(self,temp):
        if temp.left is not None:
            self.callpostOrder(temp.left)
        if temp.right is not None:
            self.callpostOrder(temp.right)
        print(temp.val,end=" ")

    def callInOrder(self,temp):
        if temp.left is not None:
            self.callInOrder(temp.left)
        print(temp.val,end=" ")
        if temp.right is not None:
            self.callInOrder(temp.right)
        

bt = BST()

# l1 = [50,25,22,23,30,28,21,24,18,20]

# l1 = [50,30,10,40,80,60,70,75,59,65,72,100,90]

# l1 = [50,30,10,80,60,58,59,70,65,75,72,100,90]
l1 = [-10,-3,0,5,9]
for i in l1:
    bt.insert(i)

# bt.preOrder()
# print()
# bt.postOrder()
# print()
bt.InOrder()
print()
bt.delete(50)
# bt.delete(10)
# bt.delete(64)
bt.InOrder()
print()
# print(bt.root.val," navo root")
# print(bt.search(16))
    

