"""
Python 101 — Final Project
Bank Account Simulator
Complete the code below following the TODOs and pseudocode provided.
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
        # TODO:
        # if amount is positive:
        #     increase balance by amount
        # else:
        #     print "Deposit must be positive"
        pass
    
    def withdraw(self, amount: float):
        """Withdraw money if sufficient funds exist."""
        # TODO:
        # if amount is positive AND amount <= balance:
        #     decrease balance by amount
        # else:
        #     print "Insufficient funds or invalid amount"
        pass
    
    def get_balance(self) -> float:
        """Return the current account balance."""
        # TODO:
        # return the balance
        pass


#**********************************************************
# Subclass: SavingsAccount (inherits from Account)
#**********************************************************

class SavingsAccount(Account):
    """Subclass that adds interest functionality."""
    
    def __init__(self, owner: str, balance: float = 0.0, interest_rate: float = 0.02):
        # TODO:
        # call the parent constructor using super()
        # store interest_rate
        pass
    
    def apply_interest(self):
        """Apply interest to the account balance."""
        # TODO:
        # increase balance by (balance * interest_rate)
        pass


#**********************************************************
# Transaction Class
#**********************************************************

class Transaction:
    """Represents a single deposit or withdrawal event."""
    
    def __init__(self, account_owner: str, transaction_type: str, amount: float):
        self.account_owner = account_owner
        self.transaction_type = transaction_type
        self.amount = amount
    
    def __str__(self):
        """Readable summary of the transaction."""
        # TODO:
        # return a string like:
        # "Deposit of $100.00 by Alice"
        pass


#**********************************************************
# Bank Class
#**********************************************************

class Bank:
    """Manages multiple accounts and all transactions."""
    
    def __init__(self):
        # TODO:
        # initialize self.accounts as an empty dictionary {}
        # initialize self.transactions as an empty list []
        pass
    
    def add_account(self, account: Account):
        """Add a new account to the bank."""
        # TODO:
        # store account in self.accounts using account.owner as the key
        pass
    
    def transfer(self, from_owner: str, to_owner: str, amount: float):
        """Transfer money from one account to another."""
        # TODO:
        # check if both owners exist in self.accounts
        # if not, print "Account not found" and return
        #
        # withdraw amount from sender's account
        # deposit amount into receiver's account
        # create a Transaction object and append it to self.transactions
        pass
    
    def print_summary(self):
        """Print all account balances and transactions."""
        # TODO:
        # for each account in self.accounts:
        #     print owner's name and balance
        #
        # print all transactions in self.transactions
        pass


#**********************************************************
# Bonus Task (Create Your Own)
#**********************************************************

# TODO:
# Add one new method or subclass of your choice.
# Examples:
#   - CheckingAccount with overdraft limit
#   - close_account() that removes an account from the bank
#   - print_statement(owner) to show all transactions for one account


#**********************************************************
# Testing Area
#**********************************************************

if __name__ == "__main__":
    # TODO: Write at least 3 test cases below.
    # Example pseudocode:
    #
    # 1. Create two accounts (Alice and Bob)
    # 2. Deposit some money into both
    # 3. Withdraw from one account
    # 4. Transfer money between them
    # 5. Apply interest to savings account
    # 6. Print the final summary
    pass
