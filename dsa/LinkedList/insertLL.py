class Node():
    def __init__(self,val):
        self.val = val 
        self.next = None

class LinkedList():
    def __init__(self):
        self.head = None

    def insert(self,val):
        n = Node(val)
        if self.head == None:
            self.head = n
            return 
        
        temp = self.head

        if val < temp.val:
            n.next = temp
            self.head = n
            return
        
        while(temp.next is not None):
            if val < temp.next.val:
                break
            temp = temp.next

        
        n.next = temp.next
        temp.next = n
        
    def printLL(self):
        temp = self.head
        while(temp is not None):
            print(temp.val,end="-->")
            temp = temp.next
    def printLLrec(self):
        self.rec(self.head)
    def rec(self,temp):
        if temp is not None:
            self.rec(temp.next)
            print(temp.val,end="-->")


ll = LinkedList()
l1 = [8,2,650,10,44,90,32,88,63,64,7]

for i in l1:
    ll.insert(i)

ll.printLL()
print()
ll.printLLrec()

