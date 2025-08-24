class icic():
    def __init__(self,name,contactNo):
        self.name = name
        self.contactNo = contactNo
        self.accBal = 1000

    def withdraw(self,withAmt):
        if withAmt<self.accBal:
            self.accBal-= withAmt
            print(f'succesfully withdraw{withAmt} amount')
        else:
            print("insufficeint balance")

    def deposit(self,depAmt):
        self.accBal += depAmt
        print(f'succesfully deposited {depAmt}')

    def accDetails(self):
        print(f'name : {self.name}')
        print(f'contact no : {self.contactNo}')
        print(f'Account Balance : {self.accBal}')


class customer(icic):
    def __init__(self, name, contactNo):
        super().__init__(name, contactNo)

    def with_amt(self,bal):
        super().withdraw(bal)

    def dep_amt(self,bal):
        super().deposit(bal)

c1 = customer("Nirav",9586837258)
c1.dep_amt(1500)
c1.with_amt(2000)
c1.accDetails()