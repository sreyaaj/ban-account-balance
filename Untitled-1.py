class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Amount Deposited")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Amount Withdrawn")
        else:
            print("Insufficient Balance")

    def display(self):
        print("Current Balance =", self.balance)


b = BankAccount(1000)

b.deposit(500)
b.withdraw(300)
b.display()