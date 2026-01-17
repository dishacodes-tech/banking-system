from datetime import datetime

class Account:
    def __init__(self, name, password, balance=0, transactions=None):
        self.name = name
        self.password = password
        self.balance = balance
        self.transactions = transactions or []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be positive!")
            return False
        self.balance += amount
        self.add_transaction("deposit", amount)
        print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be positive!")
            return False
        if amount > self.balance:
            print("Insufficient funds!")
            return False
        self.balance -= amount
        self.add_transaction("withdraw", amount)
        print(f"Withdrew ₹{amount}. New balance: ₹{self.balance}")
        return True

    def add_transaction(self, t_type, amount):
        self.transactions.append({
            "type": t_type,
            "amount": amount,
            "date": datetime.now().strftime("%d-%m- %Y %H:%M:%S")
        })

    def get_balance(self):
        return self.balance