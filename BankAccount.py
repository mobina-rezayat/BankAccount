class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("موجودی باید عددی باشد.")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد.")

        self._balance = value

    def deposit(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("مبلغ واریز باید عددی باشد.")

        if amount <= 0:
            raise ValueError("مبلغ واریز باید بزرگ‌تر از صفر باشد.")

        self.balance = self.balance + amount

    def withdraw(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("مبلغ برداشت باید عددی باشد.")

        if amount <= 0:
            raise ValueError("مبلغ برداشت باید بزرگ‌تر از صفر باشد.")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست.")

        self.balance = self.balance - amount


# Test Code

account = BankAccount("Ali", 5000)

print("Owner:", account.owner)
print("Initial balance:", account.balance)

account.deposit(2000)
print("After deposit:", account.balance)

account.withdraw(1000)
print("After withdrawal:", account.balance)

try:
    account.balance = -500
except ValueError as error:
    print("Negative balance test:", error)

print("Final balance:", account.balance)

try:
    account.deposit(0)
except ValueError as error:
    print("Zero deposit test:", error)

try:
    account.withdraw(-100)
except ValueError as error:
    print("Negative withdrawal test:", error)

try:
    account.withdraw(10000)
except ValueError as error:
    print("Insufficient funds test:", error)
