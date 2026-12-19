from BankAccount import BankAccount

class SavingsAccount(BankAccount):
    min_balance = 25000

    def verify_min_balance(self, amount):
        if self.balance - amount < self.min_balance:
            print("The final amount must be over 25000")
        else:
            self.withdraw_money(amount)


    # Method that add passengers until the maximum is fullfilled
#general_bank_account = BankAccount.BankAccount()

leonardo_bank_account = SavingsAccount()
andres_bank_account = SavingsAccount()


# Deposit Money
leonardo_bank_account.deposit_money(40000)
andres_bank_account.deposit_money(60000)

# withdraw Money
leonardo_bank_account.verify_min_balance(16000)

print(leonardo_bank_account.balance)
print(andres_bank_account.balance)