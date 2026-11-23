class Wallet:
    def __init__(self, balance=0):
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive")
            return
        self.__balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive")
            return
        if amount > self.__balance:
            print("Not enough balance")
            return
        self.__balance -= amount
        print(f"Withdrew: {amount}")

    @property
    def balance(self):
        return self.__balance

w = Wallet(1000)
w.deposit(500)
w.withdraw(200)
print("Balance:", w.balance)