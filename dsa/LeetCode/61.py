class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):

    def __init__(self):
        self.head = None
    
    def isEmpty(self):
        if self.head == None:
            return True
        
    def insert_at_last(self,val):
        newNode = ListNode(val)

        if self.isEmpty():
            self.head = newNode
            return
            
        temp = self.head
        while(temp.next!= None):
            temp = temp.next
        temp.next = newNode

    def printList(self):
        if self.head == None:
            return
        temp = self.head
        while(temp !=None):
            print(temp.val,end="-->")
            temp = temp.next



    def rotateRight(self,k):
        for i in range(k):
            temp = self.head
            while(temp.next.next != None):
                temp = temp.next

            temp.next.next = self.head
            self.head = temp.next
            temp.next = None
        


        

ss = Solution()

l1 = [1]
for i in l1:
    ss.insert_at_last(i)

ss.printList()
print()
ss.rotateRight(4)
ss.printList()
