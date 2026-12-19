class BankAccount:

    def __init__(self):
        self.balance = 0

    def deposit_money(self, amount):
        self.balance += amount
        return self.balance

    def withdraw_money(self, amount):
        self.balance -= amount
        return self.balance

