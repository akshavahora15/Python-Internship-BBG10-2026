class Account:
    def get_interest_rate(self):
        return 4  

class SavingsAccount(Account):
    def get_interest_rate(self):
        return super().get_interest_rate() + 2 

class FixedDeposit(Account):
    def get_interest_rate(self):
        return super().get_interest_rate() + 3

accounts = [Account(), SavingsAccount(), FixedDeposit()]

for acc in accounts:
    print(f"{acc.__class__.__name__}: {acc.get_interest_rate()}%")