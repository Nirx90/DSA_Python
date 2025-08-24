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



    def reverseKgroup(self,k):
        temp = self.head
        
        count = 0
        while(temp):
            count += 1
            temp = temp.next

        tc = count % k 
        count -= tc

        temp = self.head
        tm = []
        for i in range(int(count/k)):
            tl = []
            for j in range(k):
                tl.append(temp.val)
                temp = temp.next
            tm.append(tl)

        temp = self.head
        for i in range(int(count/k)):
            m = k-1
            for j in range(k):
                temp.val = tm[i][m-j]
                temp = temp.next
            
        return head
        


        

ss = Solution()

l1 = [1,2,3,4,5]
for i in l1:
    ss.insert_at_last(i)

ss.printList()
print()
ss.reverseKgroup(2)
ss.printList()
