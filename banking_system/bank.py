
"""
bank.py

Core business logic for the banking application.

Concepts covered:
- Classes and objects
- Dictionaries, lists and sets
- CRUD operations
- Encapsulation
- Exception handling
- Generators
- UUID
- Conditional statements
- Loops
- Polymorphism
"""

from decimal import Decimal
from datetime import datetime
from uuid import uuid4
from secrets import randbelow
from typing import Iterator

from banking_system.models import (
    Account,
    SavingsAccount,
    CurrentAccount,
    AccountType,
    Transaction,
    TransactionType,
)

from banking_system.exceptions import (
    BankingError,
    AccountNotFoundError,
    AccountAlreadyExistsError,
    AccountInactiveError,
    InvalidPINError,
    InvalidAmountError,
    InsufficientBalanceError,
    TransactionError,
)

from banking_system.utils import (
    to_decimal,
    validate_pin,
    validate_amount,
)


class Bank:
    """
    Manages bank accounts and transactions.

    All information is stored in memory.
    """

    def __init__(self, bank_name: str = "Python National Bank"):
        self.bank_name = bank_name

        # Dictionary: account number -> Account object
        self.accounts: dict[str, Account] = {}

        # List: stores all transactions
        self.transactions: list[Transaction] = []

        # Set: stores closed account numbers
        self.closed_accounts: set[str] = set()

    # --------------------------------------------------
    # 1. ACCOUNT NUMBER GENERATION
    # --------------------------------------------------

    def _generate_account_number(self) -> str:
        """Generate a unique 10-digit account number."""

        while True:
            account_number = str(1000000000 + randbelow(9000000000))

            if account_number not in self.accounts:
                return account_number

    # --------------------------------------------------
    # 2. ACCOUNT CREATION
    # --------------------------------------------------

    def create_account(
        self,
        customer_name: str,
        pin: str,
        account_type: AccountType,
        initial_balance: Decimal = Decimal("0.00"),
    ) -> Account:
        """
        Create a savings or current account.

        Returns the newly created Account object.
        """

        customer_name = customer_name.strip()

        if not customer_name:
            raise ValueError("Customer name cannot be empty.")

        if not validate_pin(pin):
            raise InvalidPINError("PIN must contain exactly four digits.")

        if not isinstance(account_type, AccountType):
            raise ValueError("Invalid account type.")

        initial_balance = to_decimal(initial_balance)

        if initial_balance < Decimal("0.00"):
            raise InvalidAmountError("Initial balance cannot be negative.")

        if (
            account_type == AccountType.SAVINGS
            and initial_balance < Decimal("500.00")
        ):
            raise InvalidAmountError(
                "Minimum savings account balance is ₹500.00."
            )

        account_number = self._generate_account_number()

        # Polymorphism: select the appropriate child class.
        if account_type == AccountType.SAVINGS:
            account = SavingsAccount(
                account_number,
                customer_name,
                pin,
                initial_balance,
            )
        else:
            account = CurrentAccount(
                account_number,
                customer_name,
                pin,
                initial_balance,
            )

        self.accounts[account_number] = account

        return account

    # --------------------------------------------------
    # 3. ACCOUNT LOOKUP
    # --------------------------------------------------

    def get_account(self, account_number: str) -> Account:
        """Find an account using its account number."""

        account = self.accounts.get(account_number)

        if account is None:
            if account_number in self.closed_accounts:
                raise AccountInactiveError("This account is closed.")

            raise AccountNotFoundError("Account not found.")

        if not account.is_active:
            raise AccountInactiveError("This account is inactive.")

        return account

    # --------------------------------------------------
    # 4. CUSTOMER AUTHENTICATION
    # --------------------------------------------------

    def authenticate(self, account_number: str, pin: str) -> Account:
        """Verify customer account number and PIN."""

        account = self.get_account(account_number)

        if not account.verify_pin(pin):
            raise InvalidPINError("Incorrect PIN.")

        return account

    # --------------------------------------------------
    # 5. TRANSACTION RECORDING
    # --------------------------------------------------

    def _record_transaction(
        self,
        account_number: str,
        transaction_type: TransactionType,
        amount: Decimal,
        description: str,
        balance_after: Decimal,
    ) -> Transaction:
        """Create and store a transaction record."""

        transaction = Transaction(
            transaction_id=str(uuid4()),
            account_number=account_number,
            transaction_type=transaction_type,
            amount=amount,
            timestamp=datetime.now(),
            description=description,
            balance_after=balance_after,
        )

        self.transactions.append(transaction)

        return transaction

    # --------------------------------------------------
    # 6. DEPOSIT
    # --------------------------------------------------

    def deposit(
        self,
        account_number: str,
        amount: Decimal,
    ) -> Transaction:
        """Deposit money into an account."""

        account = self.get_account(account_number)
        amount = to_decimal(amount)

        if not validate_amount(amount):
            raise InvalidAmountError("Deposit amount must be positive.")

        account._credit(amount)

        return self._record_transaction(
            account_number,
            TransactionType.DEPOSIT,
            amount,
            "Cash deposit",
            account.balance,
        )

    # --------------------------------------------------
    # 7. WITHDRAWAL
    # --------------------------------------------------

    def withdraw(
        self,
        account_number: str,
        amount: Decimal,
    ) -> Transaction:
        """Withdraw money from an account."""

        account = self.get_account(account_number)
        amount = to_decimal(amount)

        if not validate_amount(amount):
            raise InvalidAmountError("Withdrawal amount must be positive.")

        if amount > account.balance:
            raise InsufficientBalanceError("Insufficient account balance.")

        account._debit(amount)

        return self._record_transaction(
            account_number,
            TransactionType.WITHDRAWAL,
            amount,
            "Cash withdrawal",
            account.balance,
        )

    # --------------------------------------------------
    # 8. MONEY TRANSFER
    # --------------------------------------------------

    def transfer(
        self,
        sender_number: str,
        receiver_number: str,
        amount: Decimal,
    ) -> tuple[Transaction, Transaction]:
        """Transfer money between two accounts."""

        if sender_number == receiver_number:
            raise TransactionError(
                "Sender and receiver accounts must be different."
            )

        sender = self.get_account(sender_number)
        receiver = self.get_account(receiver_number)

        amount = to_decimal(amount)

        if not validate_amount(amount):
            raise InvalidAmountError("Transfer amount must be positive.")

        if amount > sender.balance:
            raise InsufficientBalanceError("Insufficient account balance.")

        # Validate everything before changing either balance.
        sender._debit(amount)
        receiver._credit(amount)

        debit_transaction = self._record_transaction(
            sender_number,
            TransactionType.TRANSFER,
            amount,
            f"Transfer to {receiver_number}",
            sender.balance,
        )

        credit_transaction = self._record_transaction(
            receiver_number,
            TransactionType.TRANSFER,
            amount,
            f"Transfer from {sender_number}",
            receiver.balance,
        )

        return debit_transaction, credit_transaction

    # --------------------------------------------------
    # 9. BALANCE ENQUIRY
    # --------------------------------------------------

    def get_balance(self, account_number: str) -> Decimal:
        """Return the current account balance."""

        account = self.get_account(account_number)
        return account.balance

    # --------------------------------------------------
    # 10. TRANSACTION HISTORY - GENERATOR
    # --------------------------------------------------

    def get_transactions(
        self,
        account_number: str,
    ) -> Iterator[Transaction]:
        """
        Yield transactions for one account.

        A generator returns results one at a time
        instead of building another list.
        """

        self.get_account(account_number)

        for transaction in self.transactions:
            if transaction.account_number == account_number:
                yield transaction

    # --------------------------------------------------
    # 11. ACCOUNT SEARCH
    # --------------------------------------------------

    def search_accounts(self, search_term: str) -> list[Account]:
        """Search accounts by name or account number."""

        search_term = search_term.strip().lower()

        if not search_term:
            return []

        results = []

        for account in self.accounts.values():
            if (
                search_term in account.customer_name.lower()
                or search_term in account.account_number
            ):
                results.append(account)

        return results

    # --------------------------------------------------
    # 12. APPLY INTEREST
    # --------------------------------------------------

    def apply_interest(self, account_number: str) -> Decimal:
        """Calculate and credit interest to an account."""

        account = self.get_account(account_number)
        interest = account.calculate_interest()

        if interest <= Decimal("0.00"):
            return Decimal("0.00")

        interest = to_decimal(interest)
        account._credit(interest)

        self._record_transaction(
            account_number,
            TransactionType.INTEREST,
            interest,
            "Interest credited",
            account.balance,
        )

        return interest

    # --------------------------------------------------
    # 13. CLOSE ACCOUNT
    # --------------------------------------------------

    def close_account(self, account_number: str) -> None:
        """Close an account if its balance is zero."""

        account = self.get_account(account_number)

        if account.balance != Decimal("0.00"):
            raise TransactionError(
                "Withdraw or transfer the remaining balance before closing."
            )

        account._close()
        self.closed_accounts.add(account_number)

    # --------------------------------------------------
    # 14. BANK REPORT
    # --------------------------------------------------

    def generate_report(self) -> dict:
        """Generate basic bank statistics."""

        active_accounts = [
            account
            for account in self.accounts.values()
            if account.is_active
        ]

        total_balance = sum(
            (account.balance for account in active_accounts),
            Decimal("0.00"),
        )

        return {
            "bank_name": self.bank_name,
            "total_accounts": len(active_accounts),
            "total_transactions": len(self.transactions),
            "total_balance": total_balance,
            "savings_accounts": sum(
                isinstance(account, SavingsAccount)
                for account in active_accounts
            ),
            "current_accounts": sum(
                isinstance(account, CurrentAccount)
                for account in active_accounts
            ),
        }
