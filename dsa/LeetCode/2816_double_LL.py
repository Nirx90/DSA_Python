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

    def doubleIt(self):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """

        temp = self.head
        sum = 0
        while(temp):
            sum = (sum*10)+temp.val
            temp = temp.next

        sum = sum*2
        res = [int(x) for a,x in enumerate(str(sum))] 
        head = ListNode()
        dummy = head
        for i in res:
            dummy.next = i
            dummy = dummy.next
        return dummy.next

            
ss = Solution()

l1 = [1,8,9]
# l1 = [1,1,1,1,1]
for i in l1:
    ss.insert_at_last(i)

ss.printList()
print()
ss.doubleIt()
ss.printList()
