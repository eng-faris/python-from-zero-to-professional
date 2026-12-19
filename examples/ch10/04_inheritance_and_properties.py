class Account:
    interest_percent = 2

    def __init__(self, owner, balance_cents=0):
        self.owner = owner
        self._balance_cents = balance_cents

    @property
    def balance_cents(self):
        return self._balance_cents

    def deposit(self, cents):
        if cents <= 0:
            raise ValueError("deposit must be positive")
        self._balance_cents += cents


class Savings(Account):
    interest_percent = 4

    def deposit(self, cents):
        super().deposit(cents)
        print("saved", cents)


account = Account("Sara")
account.deposit(500)
print(account.balance_cents)

try:
    account.balance_cents = 1
except AttributeError as error:
    print("AttributeError:", error)

try:
    account.deposit(-5)
except ValueError as error:
    print("ValueError:", error)

savings = Savings("Omar")
savings.deposit(100)
print(savings.interest_percent, Account.interest_percent)
print(isinstance(savings, Account), issubclass(Savings, Account))

savings.interest_percent = 9
print(savings.interest_percent, Savings.interest_percent)
