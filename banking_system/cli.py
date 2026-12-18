
"""
cli.py

Command-line interface for the banking application.

Concepts covered:
- Functions and methods
- Loops and conditional statements
- Match-case
- Exception handling
- User input
- getpass
- Menu-driven programming
"""

from decimal import Decimal
from getpass import getpass

from banking_system.bank import Bank
from banking_system.models import AccountType
from banking_system.exceptions import BankingError
from banking_system.utils import (
    to_decimal,
    format_money,
)


class BankingCLI:
    """Handles customer and administrator interaction."""

    def __init__(self):
        self.bank = Bank()

        # Demo administrator credentials.
        # Do not use hardcoded credentials in production.
        self.admin_username = "admin"
        self.admin_password = "admin123"

    # --------------------------------------------------
    # 1. DISPLAY MAIN MENU
    # --------------------------------------------------

    def display_main_menu(self):
        """Display the application main menu."""

        print("\n" + "=" * 45)
        print(f"       {self.bank.bank_name}")
        print("=" * 45)
        print("1. Customer Login")
        print("2. Create New Account")
        print("3. Administrator Login")
        print("4. Exit")
        print("=" * 45)

    # --------------------------------------------------
    # 2. MAIN APPLICATION LOOP
    # --------------------------------------------------

    def run(self):
        """Start the banking application."""

        print("\nWelcome to Python Banking Management System!")

        while True:
            self.display_main_menu()

            choice = input("Enter your choice: ").strip()

            try:
                match choice:
                    case "1":
                        self.customer_login()

                    case "2":
                        self.create_account()

                    case "3":
                        self.admin_login()

                    case "4":
                        print("Thank you for using our banking system.")
                        break

                    case _:
                        print("Invalid choice. Please try again.")

            except BankingError as error:
                print(f"\nBanking Error: {error}")

            except ValueError as error:
                print(f"\nInput Error: {error}")

            except KeyboardInterrupt:
                print("\nApplication interrupted. Goodbye!")
                break

    # --------------------------------------------------
    # 3. CREATE ACCOUNT
    # --------------------------------------------------

    def create_account(self):
        """Collect customer information and create an account."""

        print("\n--- Create New Account ---")

        customer_name = input("Customer name: ").strip()

        pin = getpass("Create 4-digit PIN: ")
        confirm_pin = getpass("Confirm PIN: ")

        if pin != confirm_pin:
            print("PIN confirmation does not match.")
            return

        print("\nAccount Types:")
        print("1. Savings Account")
        print("2. Current Account")

        choice = input("Select account type: ").strip()

        match choice:
            case "1":
                account_type = AccountType.SAVINGS

            case "2":
                account_type = AccountType.CURRENT

            case _:
                print("Invalid account type.")
                return

        initial_balance = to_decimal(
            input("Enter initial deposit: ")
        )

        account = self.bank.create_account(
            customer_name,
            pin,
            account_type,
            initial_balance,
        )

        print("\nAccount created successfully!")
        print("Account Number:", account.account_number)
        print("Customer Name:", account.customer_name)
        print("Account Type:", account.get_account_type().value)
        print("Initial Balance:", format_money(account.balance))

        print("\nKeep your account number safe.")

    # --------------------------------------------------
    # 4. CUSTOMER LOGIN
    # --------------------------------------------------

    def customer_login(self):
        """Authenticate a customer."""

        print("\n--- Customer Login ---")

        account_number = input("Account number: ").strip()
        pin = getpass("Enter PIN: ")

        account = self.bank.authenticate(account_number, pin)

        print(f"\nWelcome, {account.customer_name}!")

        self.customer_menu(account_number)

    # --------------------------------------------------
    # 5. CUSTOMER MENU
    # --------------------------------------------------

    def customer_menu(self, account_number: str):
        """Display customer banking operations."""

        while True:
            print("\n========== CUSTOMER MENU ==========")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Transfer Money")
            print("5. Transaction History")
            print("6. Apply Interest")
            print("7. Logout")
            print("===================================")

            choice = input("Enter your choice: ").strip()

            try:
                match choice:

                    case "1":
                        self.show_balance(account_number)

                    case "2":
                        self.deposit_money(account_number)

                    case "3":
                        self.withdraw_money(account_number)

                    case "4":
                        self.transfer_money(account_number)

                    case "5":
                        self.show_transactions(account_number)

                    case "6":
                        self.apply_interest(account_number)

                    case "7":
                        print("You have been logged out.")
                        break

                    case _:
                        print("Invalid choice.")

            except BankingError as error:
                print(f"Banking Error: {error}")

            except ValueError as error:
                print(f"Input Error: {error}")

            except KeyboardInterrupt:
                print("\nReturning to main menu.")
                break

    # --------------------------------------------------
    # 6. BALANCE ENQUIRY
    # --------------------------------------------------

    def show_balance(self, account_number: str):
        """Display the current balance."""

        balance = self.bank.get_balance(account_number)

        print("\nAvailable Balance:", format_money(balance))

    # --------------------------------------------------
    # 7. DEPOSIT
    # --------------------------------------------------

    def deposit_money(self, account_number: str):
        """Collect and process a deposit."""

        amount = to_decimal(
            input("Enter deposit amount: ")
        )

        transaction = self.bank.deposit(
            account_number,
            amount,
        )

        print("\nDeposit successful!")
        print("Transaction ID:", transaction.transaction_id)
        print("Deposited:", format_money(transaction.amount))
        print("New Balance:", format_money(transaction.balance_after))

    # --------------------------------------------------
    # 8. WITHDRAWAL
    # --------------------------------------------------

    def withdraw_money(self, account_number: str):
        """Collect and process a withdrawal."""

        amount = to_decimal(
            input("Enter withdrawal amount: ")
        )

        transaction = self.bank.withdraw(
            account_number,
            amount,
        )

        print("\nWithdrawal successful!")
        print("Transaction ID:", transaction.transaction_id)
        print("Withdrawn:", format_money(transaction.amount))
        print("Remaining Balance:", format_money(transaction.balance_after))

    # --------------------------------------------------
    # 9. TRANSFER
    # --------------------------------------------------

    def transfer_money(self, sender_number: str):
        """Transfer funds to another account."""

        receiver_number = input(
            "Enter receiver account number: "
        ).strip()

        amount = to_decimal(
            input("Enter transfer amount: ")
        )

        debit, credit = self.bank.transfer(
            sender_number,
            receiver_number,
            amount,
        )

        print("\nTransfer successful!")
        print("Transaction ID:", debit.transaction_id)
        print("Transferred:", format_money(amount))
        print("Remaining Balance:", format_money(debit.balance_after))

    # --------------------------------------------------
    # 10. TRANSACTION HISTORY
    # --------------------------------------------------

    def show_transactions(self, account_number: str):
        """Display customer transaction history."""

        transactions = list(
            self.bank.get_transactions(account_number)
        )

        if not transactions:
            print("\nNo transactions found.")
            return

        print("\n========== TRANSACTION HISTORY ==========")

        for transaction in transactions:
            print("-" * 45)
            print("Transaction ID:", transaction.transaction_id)
            print("Type:", transaction.transaction_type.value)
            print("Amount:", format_money(transaction.amount))
            print("Date:", transaction.timestamp.strftime(
                "%d-%m-%Y %H:%M:%S"
            ))
            print("Description:", transaction.description)
            print("Balance:", format_money(transaction.balance_after))

        print("-" * 45)

    # --------------------------------------------------
    # 11. APPLY INTEREST
    # --------------------------------------------------

    def apply_interest(self, account_number: str):
        """Apply account interest."""

        interest = self.bank.apply_interest(account_number)

        if interest == Decimal("0.00"):
            print("No interest applicable.")
            return

        print("\nInterest credited:", format_money(interest))
        print(
            "Updated Balance:",
            format_money(self.bank.get_balance(account_number))
        )

    # --------------------------------------------------
    # 12. ADMIN LOGIN
    # --------------------------------------------------

    def admin_login(self):
        """Authenticate the administrator."""

        print("\n--- Administrator Login ---")

        username = input("Username: ").strip()
        password = getpass("Password: ")

        if (
            username != self.admin_username
            or password != self.admin_password
        ):
            print("Invalid administrator credentials.")
            return

        print("\nAdministrator login successful!")

        self.admin_menu()

    # --------------------------------------------------
    # 13. ADMIN MENU
    # --------------------------------------------------

    def admin_menu(self):
        """Display administrator operations."""

        while True:
            print("\n========== ADMIN MENU ==========")
            print("1. View All Accounts")
            print("2. Search Accounts")
            print("3. Generate Bank Report")
            print("4. Close Account")
            print("5. Logout")
            print("================================")

            choice = input("Enter your choice: ").strip()

            try:
                match choice:

                    case "1":
                        self.view_all_accounts()

                    case "2":
                        self.search_accounts()

                    case "3":
                        self.generate_bank_report()

                    case "4":
                        self.close_account()

                    case "5":
                        print("Administrator logged out.")
                        break

                    case _:
                        print("Invalid choice.")

            except BankingError as error:
                print(f"Banking Error: {error}")

            except ValueError as error:
                print(f"Input Error: {error}")

            except KeyboardInterrupt:
                print("\nReturning to main menu.")
                break

    # --------------------------------------------------
    # 14. VIEW ALL ACCOUNTS
    # --------------------------------------------------

    def view_all_accounts(self):
        """Display all active accounts."""

        accounts = [
            account
            for account in self.bank.accounts.values()
            if account.is_active
        ]

        if not accounts:
            print("\nNo active accounts found.")
            return

        print("\n========== ALL ACCOUNTS ==========")

        for account in accounts:
            print("-" * 40)
            print("Account Number:", account.account_number)
            print("Customer:", account.customer_name)
            print("Type:", account.get_account_type().value)
            print("Balance:", format_money(account.balance))

    # --------------------------------------------------
    # 15. SEARCH ACCOUNTS
    # --------------------------------------------------

    def search_accounts(self):
        """Search customers by name or account number."""

        search_term = input(
            "Enter customer name or account number: "
        )

        results = self.bank.search_accounts(search_term)

        if not results:
            print("No matching accounts found.")
            return

        print("\nSearch Results:")

        for account in results:
            print("-" * 35)
            print("Account:", account.account_number)
            print("Name:", account.customer_name)
            print("Type:", account.get_account_type().value)
            print("Balance:", format_money(account.balance))

    # --------------------------------------------------
    # 16. GENERATE REPORT
    # --------------------------------------------------

    def generate_bank_report(self):
        """Display bank statistics."""

        report = self.bank.generate_report()

        print("\n========== BANK REPORT ==========")
        print("Bank Name:", report["bank_name"])
        print("Total Accounts:", report["total_accounts"])
        print("Total Transactions:", report["total_transactions"])
        print("Savings Accounts:", report["savings_accounts"])
        print("Current Accounts:", report["current_accounts"])
        print("Total Balance:", format_money(report["total_balance"]))

    # --------------------------------------------------
    # 17. CLOSE ACCOUNT
    # --------------------------------------------------

    def close_account(self):
        """Close an account through the admin menu."""

        account_number = input(
            "Enter account number to close: "
        ).strip()

        confirmation = input(
            "Are you sure you want to close this account? (yes/no): "
        ).strip().lower()

        if confirmation != "yes":
            print("Account closure cancelled.")
            return

        self.bank.close_account(account_number)

        print("Account closed successfully.")
