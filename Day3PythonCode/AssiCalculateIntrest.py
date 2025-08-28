class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Deposit amount must be greater than 0.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    def get_balance(self):
        return self.balance



class SavingsAccount(BankAccount):
    def __init__(self, account_holder, balance=0, interest_rate=0.05):
        super().__init__(account_holder, balance)
        self.interest_rate = interest_rate   # Default 5%

    def calculate_interest(self):
        interest = self.balance * self.interest_rate
        print(f"Interest on current balance: ₹{interest}")
        return interest

    def add_interest(self):
        interest = self.calculate_interest()
        self.balance += interest
        print(f"Interest of ₹{interest} added. New balance: ₹{self.balance}")



savings = SavingsAccount("Ravi", 20000, 0.06)  # 6% interest
savings.deposit(3000)
savings.withdraw(5000)
savings.calculate_interest()
savings.add_interest()
print("Final Balance:", savings.get_balance())