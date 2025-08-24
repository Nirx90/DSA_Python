class Bank:
    bank_balance = 0
    def __init__(self,name):
        # Dictionary to store customer details with initial amount as 0
        self.name = name
        self.account_balance = 1000

        # Counter for deposits and withdrawals
        self.deposits_count = 0
        self.withdrawals_count = 0
        self.total_deposited_amount = 0
        self.total_withdrawal_amount = 0

    def deposit(self, amount):
        
        self.account_balance += amount
        self.deposits_count += 1
        self.total_deposited_amount += amount
        self.bank_balance += amount

    def withdraw(self, amount):
        if self.account_balance >= amount:
                self.account_balance -=  amount
                self.total_withdrawal_amount -= self.bank_balance + amount
                self.withdrawals_count += 1
                self.bank_balance -= amount
        else:
                print("Insufficient balance!")
         
    def get_customer_balance(self):
        return self.account_balance

    def get_total_customers(self):
        return len(self.objList)

    def get_total_deposits(self):
        return self.deposits_count

    def get_total_withdrawals(self):
        return self.withdrawals_count
    
    def get_total_deposited_amount(self):
        return self.total_deposited_amount
    
    def get_total_remaining_amount(self):
        return self.bank_balance
    
objList = []
objList.append(Bank("nirav"))
objList.append(Bank("shakshi"))
objList.append(Bank("Parth"))

objList[0].deposit(500)
objList[1].withdraw(200)
#bank.withdraw(1, 500)
#bank.withdraw(2, 1000)
#bank.withdraw(3, 500)  # This will print "Customer ID not found!"

#print(f"Balance for customer 1 {objList[0].name}: {objList[0].get_customer_balance()}")
#print(f"Balance for customer 2 {objList[1].name}: {objList[1].get_customer_balance()}")
for i in range(len(objList)):
     print(f"Balance for customer 1 {objList[i].name}: {objList[i].get_customer_balance()}")


# print(f"Total deposits: {objList.get_total_deposits()}")
# print(f"Total withdrawals: {objList.get_total_withdrawals()}")
# print(f"Total diposited amount: {objList.get_total_deposited_amount()}")
# print(f"Total remaining balance in bank : {objList.get_total_remaining_amount()}")