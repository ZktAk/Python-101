"""
Python 101 — Final Project
Bank Account Simulator (Expected Solution)
"""

#**********************************************************
# Base Class: Account
#**********************************************************

class Account:
    """Base class for a simple bank account."""

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float):
        """Deposit money into the account."""
        if amount > 0:
            self.balance += amount
            print(f"Deposit of ${amount:.2f} by {self.owner}")
        else:
            print("Deposit must be positive.")

    def withdraw(self, amount: float):
        """Withdraw money if sufficient funds exist."""
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawal of ${amount:.2f} by {self.owner}")
        else:
            print("Insufficient funds or invalid amount.")

    def get_balance(self) -> float:
        """Return the current account balance."""
        return self.balance


#**********************************************************
# Subclass: SavingsAccount
#**********************************************************

class SavingsAccount(Account):
    """Subclass that adds interest functionality."""

    def __init__(self, owner: str, balance: float = 0.0, interest_rate: float = 0.02):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        """Apply interest to the account balance."""
        interest = self.balance * self.interest_rate
        self.balance += interest
        print(f"Interest of ${interest:.2f} applied to {self.owner}'s account.")


#**********************************************************
# Subclass: CheckingAccount (Bonus Example)
#**********************************************************

class CheckingAccount(Account):
    """Subclass that allows overdraft up to a limit."""

    def __init__(self, owner: str, balance: float = 0.0, overdraft_limit: float = 100.0):
        super().__init__(owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount: float):
        """Withdraw money, allowing overdraft up to a limit."""
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif self.balance - amount >= -self.overdraft_limit:
            self.balance -= amount
            print(f"Withdrawal of ${amount:.2f} by {self.owner} (Checking Account)")
        else:
            print(f"Overdraft limit exceeded for {self.owner}.")


#**********************************************************
# Transaction Class
#**********************************************************

class Transaction:
    """Represents a single deposit, withdrawal, or transfer event."""

    def __init__(self, account_owner: str, transaction_type: str, amount: float):
        self.account_owner = account_owner
        self.transaction_type = transaction_type
        self.amount = amount

    def __str__(self):
        """Readable summary of the transaction."""
        return f"{self.transaction_type.capitalize()} of ${self.amount:.2f} by {self.account_owner}"


#**********************************************************
# Bank Class
#**********************************************************

class Bank:
    """Manages multiple accounts and all transactions."""

    def __init__(self):
        self.accounts = {}
        self.transactions = []

    def add_account(self, account: Account):
        """Add a new account to the bank."""
        if account.owner in self.accounts:
            print(f"Account for {account.owner} already exists.")
        else:
            self.accounts[account.owner] = account
            print(f"Account added for {account.owner}.")

    def transfer(self, from_owner: str, to_owner: str, amount: float):
        """Transfer money from one account to another."""
        if from_owner not in self.accounts or to_owner not in self.accounts:
            print("Account not found.")
            return

        from_acc = self.accounts[from_owner]
        to_acc = self.accounts[to_owner]

        if from_acc.balance < amount:
            print("Insufficient funds for transfer.")
            return

        from_acc.withdraw(amount)
        to_acc.deposit(amount)

        self.transactions.append(Transaction(from_owner, "transfer", amount))
        print(f"Transfer of ${amount:.2f} from {from_owner} to {to_owner}")

    def print_summary(self):
        """Print all account balances and transactions."""
        print("\n--- Bank Account Summary ---")
        for owner, account in self.accounts.items():
            print(f"{owner}: ${account.get_balance():.2f}")
        print("-----------------------------\n")

        if self.transactions:
            print("Recent Transactions:")
            for t in self.transactions:
                print(f"  - {t}")
        else:
            print("No transactions yet.")


#**********************************************************
# Bonus Method Example
#**********************************************************

    def close_account(self, owner: str):
        """Close an existing account."""
        if owner in self.accounts:
            del self.accounts[owner]
            print(f"Account for {owner} has been closed.")
        else:
            print(f"No account found for {owner}.")


#**********************************************************
# Testing Section
#**********************************************************

if __name__ == "__main__":
    # Create the bank
    bank = Bank()

    # Create accounts
    alice = SavingsAccount("Alice", 1000, 0.05)
    bob = CheckingAccount("Bob", 500, 150)

    # Add accounts to the bank
    bank.add_account(alice)
    bank.add_account(bob)

    # Perform deposits and withdrawals
    alice.deposit(250)
    bob.withdraw(100)
    alice.apply_interest()

    # Perform a transfer
    bank.transfer("Alice", "Bob", 200)

    # Print summary
    bank.print_summary()

    # Close an account (bonus)
    bank.close_account("Bob")

    # Print summary again
    bank.print_summary()
