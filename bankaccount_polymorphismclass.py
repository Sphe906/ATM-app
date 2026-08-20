class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough cash")
        else:
            self.balance -= amount

    def show_balance(self):
        print(f"{self.owner} Balance:{self.balance}")


acc = BankAccount("Zuma", 30000)
acc.deposit(15000)
acc.withdraw(5000)
acc.show_balance()

acc = BankAccount("Njabulo Sangweni", 40000)
acc.deposit(10000)
acc.withdraw(20000)
acc.show_balance()
