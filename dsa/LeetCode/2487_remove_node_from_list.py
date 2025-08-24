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

    def removeNodes(self):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        temp = self.head
        stack = []
        while temp:
            while stack and stack[-1].val < temp.val:
                stack.pop()
            stack.append(temp)
            temp = temp.next
        
        next = None
        while stack:
            temp = stack.pop()
            temp.next = next
            next = temp
        
        return temp

            
ss = Solution()

l1 = [5,2,13,3,8]
# l1 = [1,1,1,1,1]
for i in l1:
    ss.insert_at_last(i)

ss.printList()
print()
ss.removeNodes()
ss.printList()
