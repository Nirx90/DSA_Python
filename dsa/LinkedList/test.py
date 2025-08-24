class Node():
    def __init__(self,val,next = None):
        self.val = val
        self.next = next

    def printLL(self):
        if self.next:
            print(self.val,end=" ")
            self.next.printLL()



head = Node(4)
head.next = Node(5)
head.next.next = Node(8)    
head.next.next.next = Node(25) 
head.printLL()