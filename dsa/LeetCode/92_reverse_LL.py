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

    def reverseBetween(self,left: int, right: int):
        temp = self.head
        nl = []
        while(temp):
            nl.append(temp.val)
            temp = temp.next

        first,last = left-1,right-1
        mid = last - first
        print(mid//2)
        if first >= 0 and last < len(nl):
            for i in range((mid//2)+1 if mid > 1 else mid):
                nl[first+i],nl[last-i] = nl[last-i],nl[first+i]

        head = ListNode()
        temp = head
        for i in nl:
            temp.next = ListNode(i)
            temp = temp.next

        return head.next
    
    def check(self):
        temp = self.reverseBetween(2,4)
        while(temp):
            print(temp.val,end="-->")
            temp = temp.next

            
ss = Solution()

l1 = [1,2,3,4,5]
# l1 = [1,1,1,1,1]
for i in l1:
    ss.insert_at_last(i)

ss.printList()
print()
# ss.removeElements(6)
# ss.printList()
ss.check()
