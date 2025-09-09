#Baha Imran
#100976804
#Question 6: Custom Exceptions & Error Handling

#Create a class BankAccount that raises a LowBalanceError exception when a withdrawal would result in a negative balance

class LowBalanceError(Exception):
    pass

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise LowBalanceError("Insufficient funds")
        self.balance -= amount
        return self.balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def get_balance(self):
        return self.balance

    def __str__(self):
        return f"Balance: ${self.balance}"

account = BankAccount(1000)

try:
    account.withdraw(2000)
except LowBalanceError as e:
    print(e)