from datetime import datetime


class InsufficientFundsError(Exception):
    """Raised when withdrawal amount is more than the available balance."""


class BankAccount:
    def __init__(self, account_no, holder_name, balance=0.0):
        self.account_no = account_no
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        print(f"Rs. {amount:.2f} deposited.")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise InsufficientFundsError("Insufficient balance.")
        self.balance -= amount
        print(f"Rs. {amount:.2f} withdrawn.")

    def display_balance(self):
        print(f"Account {self.account_no} | {self.holder_name} | "
              f"Balance: Rs. {self.balance:.2f}")


class SavingsAccount(BankAccount):
    """Inheritance: a savings account is a bank account with interest."""

    def __init__(self, account_no, holder_name, balance=0.0, interest_rate=4.0):
        super().__init__(account_no, holder_name, balance)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        print(f"Interest of Rs. {interest:.2f} added.")

    # Polymorphism: same method name, different behaviour
    def display_balance(self):
        super().display_balance()
        print(f"Interest rate: {self.interest_rate}%")


def main():
    account = SavingsAccount("SB1001", "Nanthini", 5000)
    print("Session time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    while True:
        print("\n===== BANK MENU =====")
        print("1. Deposit\n2. Withdraw\n3. Display Balance\n4. Add Interest\n5. Exit")
        choice = input("Choose an option (1-5): ")

        try:
            if choice == "1":
                account.deposit(float(input("Enter amount: ")))
            elif choice == "2":
                account.withdraw(float(input("Enter amount: ")))
            elif choice == "3":
                account.display_balance()
            elif choice == "4":
                account.add_interest()
            elif choice == "5":
                print("Thank you!")
                break
            else:
                print("Invalid option.")
        except ValueError as e:
            print("Error:", e)
        except InsufficientFundsError as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
