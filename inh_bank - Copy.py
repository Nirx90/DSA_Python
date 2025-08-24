class icici:
    def __init__(self,name,age,contact,accbal):
        self.name = name
        self.age = age
        self.contact = contact
        self.accBal = accbal
    def withdraw(self, withamt):
        if self.accBal >= withamt:
            self.accBal -= withamt
            print(f'Withdrawal successful.Updated balance: {self.accBal}/- ₹')
        else:
            print('Insufficient Balance')
    def deposit(self, depoamt):
        self.accBal += depoamt
        print(f'Deposit successful.Updated balance: {self.accBal}/- ₹')
    def accdetails(self):
        print('\nHERE\'S YOUR CURRENT STATUS')
        print(f'Name: {self.name}\nAge: {self.age}\n'
            f'Contact No.: {self.contact}\nPrevious Balance: {self.accBal}/- ₹\n'
            f'Current Balance: {self.accBal}/- ₹')
        # print(input(f'---------------------\nPress ENTER to proceed further.'))
    def recur(p,r,n,t):
        amt = p*((1+r/n)**(n*t)-1)/(r/n)
        return f'\nAMT = ₹{amt}'
    def showbalance(self):
        print(f'Current Balance: {self.accBal}/- ₹')


class customer(icici):
    def __init__(self,name,age,contact,accbal,address):
        super().__init__(name,age,contact,accbal)
        self.address = address
    def withdraw_amt(self,bal):
        super().withdraw(bal)
    def deposit_amt(self,bal):
        super().deposit(bal)
    


# withdraw = int(input('Enter Withdrawal Amount: '))
# deposite = int(input('Enter '))


cus1 = customer('Mayank',23,9512691345,1000,'Surat')
cus1.withdraw_amt(500)
cus1.accdetails()
cus1.deposit_amt(100000)
cus1.accdetails()
# cus1.withdraw_amt(100)
# cus1.accdetails()
# cus1.withdraw_amt(500)
# cus1.accdetails()






