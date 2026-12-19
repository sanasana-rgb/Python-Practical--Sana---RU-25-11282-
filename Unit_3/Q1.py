class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, balance):
        self.__balance = balance
        self._acc_no = acc_no
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit successful")
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def transfer(self, receiver, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            receiver.__balance += amount
            self.history.append("Transferred: " + str(amount))
            receiver.history.append("Received: " + str(amount))
            print("Transfer successful")
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate

    @staticmethod
    def validate(acc_no):
        return len(str(acc_no)) == 10 and str(acc_no).isdigit()


a1 = BankAccount("1234567890", 5000)
a2 = BankAccount("9876543210", 3000)

a1.deposit(1000)
a1.withdraw(500)
a1.transfer(a2, 1000)

print("Account 1 Balance:", a1.get_balance())
print("Account 2 Balance:", a2.get_balance())

BankAccount.update_rate(7)
print("Interest Rate:", BankAccount.interest_rate)
print("Total Accounts:", BankAccount.total_accounts)
print("Valid Account:", BankAccount.validate("1234567890"))
print("Transaction History:", a1.history)
