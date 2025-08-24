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

    def deleteDuplicates(self):

        temp = self.head
        while temp.next.next is not None:
            if temp.val == temp.next.val:
                temp.next = temp.next.next
            else:
                temp = temp.next
        if temp.val == temp.next.val:
            temp.next = temp.next.next
        

ss = Solution()

l1 = [1,1,3]
for i in l1:
    ss.insert_at_last(i)

ss.printList()
print()
ss.deleteDuplicates()
ss.printList()
