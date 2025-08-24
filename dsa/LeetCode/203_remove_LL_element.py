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

    def removeElements(self,val: int):
        if not self.head:
            return None
        
        temp = self.head
        while temp:
            if temp.val != val:
                break
            if temp.val == val:
                self.head = temp.next
            temp = temp.next
        temp = self.head
        while(temp):
            if temp.next.val == val:
                temp.next = temp.next.next
            temp = temp.next
            
        # return head

            
ss = Solution()

l1 = [6,6,6,1,2,3,6]
# l1 = [1,1,1,1,1]
for i in l1:
    ss.insert_at_last(i)

ss.printList()
print()
ss.removeElements(6)
ss.printList()
