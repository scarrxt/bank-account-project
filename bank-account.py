"""
Bank Account Management System
--------------------------------
This program demonstrates Object-Oriented Programming concepts:
- Abstraction (using abstract base class)
- Encapsulation (private attributes with getters and setters)
- Polymorphism (method overriding in subclasses)
- Error handling (handling invalid transactions)

Group 2 Project
"""

from abc import ABC, abstractmethod


class Account(ABC):
    """
    Abstract Base Class representing a generic bank account.

    This class defines the structure for all account types.
    It enforces implementation of deposit, withdraw,
    and calculate_interest methods in subclasses.
    """

    def __init__(self, account_number, account_holder, balance):
        # Private attributes (Encapsulation)
        self.__account_number = account_number
        self.__account_holder = account_holder
        self.__balance = balance

    # -------------------------
    # Getter Methods
    # -------------------------

    def get_account_number(self):
        return self.__account_number

    def get_account_holder(self):
        return self.__account_holder

    def get_balance(self):
        return self.__balance

    # -------------------------
    # Setter Method
    # -------------------------

    def set_balance(self, amount):
        self.__balance = amount

    # -------------------------
    # Abstract Methods
    # -------------------------

    @abstractmethod
    def deposit(self, amount):
        """Deposit money into the account."""
        pass

    @abstractmethod
    def withdraw(self, amount):
        """Withdraw money from the account."""
        pass

    @abstractmethod
    def calculate_interest(self):
        """Calculate interest for the account."""
        pass

    # -------------------------
    # Display Method
    # -------------------------

    def display_info(self):
        """Display account details."""
        print("\nAccount Type:", self.__class__.__name__)
        print("Account Number:", self.get_account_number())
        print("Account Holder:", self.get_account_holder())
        print("Current Balance: ₦", self.get_balance())


# =========================================================
# Savings Account Class
# =========================================================

class SavingsAccount(Account):
    """
    SavingsAccount class inherits from Account.

    This account type earns interest.
    """

    def __init__(self, account_number, account_holder, balance, interest_rate):
        super().__init__(account_number, account_holder, balance)
        self.__interest_rate = interest_rate  # Private attribute

    def deposit(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Deposit amount must be positive.")
            new_balance = self.get_balance() + amount
            self.set_balance(new_balance)
            print("Deposit successful.")
        except ValueError as e:
            print("Error:", e)

    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Withdrawal amount must be positive.")
            if amount > self.get_balance():
                raise ValueError("Insufficient funds.")
            new_balance = self.get_balance() - amount
            self.set_balance(new_balance)
            print("Withdrawal successful.")
        except ValueError as e:
            print("Error:", e)

    def calculate_interest(self):
        """Calculate and add interest to the balance."""
        interest = self.get_balance() * self.__interest_rate
        new_balance = self.get_balance() + interest
        self.set_balance(new_balance)
        print("Interest added:", interest)


# =========================================================
# Current Account Class
# =========================================================

class CurrentAccount(Account):
    """
    CurrentAccount class inherits from Account.

    This account type does not earn interest.
    """

    def deposit(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Deposit amount must be positive.")
            new_balance = self.get_balance() + amount
            self.set_balance(new_balance)
            print("Deposit successful.")
        except ValueError as e:
            print("Error:", e)

    def withdraw(self, amount):
        try:
            if amount <= 0:
                raise ValueError("Withdrawal amount must be positive.")
            if amount > self.get_balance():
                raise ValueError("Insufficient funds.")
            new_balance = self.get_balance() - amount
            self.set_balance(new_balance)
            print("Withdrawal successful.")
        except ValueError as e:
            print("Error:", e)

    def calculate_interest(self):
        """Current accounts do not earn interest."""
        print("No interest for Current Account.")


# =========================================================
# Main Program (Object Demonstration)
# =========================================================

def main():
    """
    Main function demonstrating polymorphism and account operations.
    """

    # Creating objects of different account types
    savings = SavingsAccount("SA001", "Joe Smith", 50000, 0.05)
    current = CurrentAccount("CA001", "John Doe", 30000)

    # Storing objects in a list (Polymorphism)
    accounts = [savings, current]

    # Performing operations polymorphically
    for account in accounts:
        account.display_info()
        account.deposit(10000)
        account.withdraw(5000)
        account.calculate_interest()
        account.display_info()


# Run the program
if __name__ == "__main__":
    main()