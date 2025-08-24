# Definition for singly-linked list.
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

    def removeNthFromEnd(self,n):
        """
        :type head: ListNode
        :type n: int
        :rtype: ListNode
        """
        temp = self.head
        count=0
        while(temp):
            count+=1
            temp = temp.next

        if n==1 and count==1:
            self.head = None
            return
        temp = self.head
        for i in range(count-n-1):
            temp = temp.next

        print(temp.val)
        temp.next = temp.next.next

so = Solution()

l1 = [1]
for i in l1:
    so.insert_at_last(i)

so.printList()
so.removeNthFromEnd(1)
so.printList()