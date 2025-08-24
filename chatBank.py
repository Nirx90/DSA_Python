class Bank:
    bank_balance = 0
    def __init__(self):
        # Dictionary to store customer details with initial amount as 0
        self.customers = {}
        self.account_balance = 1000

        # Counter for deposits and withdrawals
        self.deposits_count = 0
        self.withdrawals_count = 0
        self.total_deposited_amount = 0
        self.total_withdrawal_amount = 0

    def deposit(self, customer_id, amount):
        if customer_id in self.customers:
            self.customers[customer_id] += amount
        else:
            self.customers[customer_id] = amount
        self.deposits_count += 1
        self.total_deposited_amount += amount
        self.bank_balance += amount

    def withdraw(self, customer_id, amount):
        if customer_id in self.customers:
            if self.customers[customer_id] >= self.account_balance +amount:
                self.customers[customer_id] -= self.account_balance + amount
                self.withdrawals_count += 1
                self.bank_balance -= amount
            else:
                print("Insufficient balance!")
        else:
            print("Customer ID not found!")
         
    def get_customer_balance(self, customer_id):
        return self.customers.get(customer_id, 0)

    def get_total_customers(self):
        return len(self.customers)

    def get_total_deposits(self):
        return self.deposits_count

    def get_total_withdrawals(self):
        return self.withdrawals_count
    
    def get_total_deposited_amount(self):
        return self.total_deposited_amount
    
    def get_total_remaining_amount(self):
        return self.bank_balance
    


# Sample usage
bank = Bank()

bank.deposit(1, 1000)
bank.deposit(2, 2000)
bank.deposit(3, 450)
#bank.withdraw(1, 500)
#bank.withdraw(2, 1000)
#bank.withdraw(3, 500)  # This will print "Customer ID not found!"

print(f"Balance for customer 1: {bank.get_customer_balance(1)}")
print(f"Balance for customer 2: {bank.get_customer_balance(2)}")

print(f"Total customers: {bank.get_total_customers()}")
print(f"Total deposits: {bank.get_total_deposits()}")
print(f"Total withdrawals: {bank.get_total_withdrawals()}")
print(f"Total diposited amount: {bank.get_total_deposited_amount()}")
print(f"Total remaining balance in bank : {bank.get_total_remaining_amount()}")