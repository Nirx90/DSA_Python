class test():
    n=40
    def __init__(self,a,b):
        self.a =a
        self.b = b
    def toDisp(self):
        print(self.a)
        print(self.b)
        print(self.n)

t1 = test(20,10)
t1.toDisp()

test.n= 200
t2 = test(50,60)
t2.toDisp()


class Bank():
    b_Name = "SBI"

    def __init__(self) :
       self. accBalance = 1000
    def show(self):
        print("Your Account Balance is",self.accBalance)
    def deposite(self,dAmout):
        self.accBalance += dAmout
    def withdraw(self,wAmout):
        if self.accBalance > wAmout:
            self.accBalance -= wAmout
        else:
            print("insufficent Balance")

nirav = Bank()
print(nirav.b_Name)
nirav.show()
nirav.withdraw(724)
nirav.show()


