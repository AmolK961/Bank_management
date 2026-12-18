
"""
test_bank.py

Automated unit tests for the banking application.

Concepts covered:
- unittest
- TestCase
- setUp()
- Assertions
- Exception testing
- Test isolation
"""

import unittest
from decimal import Decimal

from banking_system.bank import Bank
from banking_system.models import AccountType

from banking_system.exceptions import (
    InvalidPINError,
    InsufficientBalanceError,
    InvalidAmountError,
    AccountNotFoundError,
    AccountInactiveError,
    TransactionError,
)


class TestBankingSystem(unittest.TestCase):
    """Test cases for banking operations."""

    def setUp(self):
        """
        Runs before every test method.

        Each test receives a fresh Bank object.
        """

        self.bank = Bank("Test Bank")

        self.account1 = self.bank.create_account(
            "Amol",
            "1234",
            AccountType.SAVINGS,
            Decimal("10000.00"),
        )

        self.account2 = self.bank.create_account(
            "Rahul",
            "5678",
            AccountType.CURRENT,
            Decimal("5000.00"),
        )

    # -----------------------------------------
    # ACCOUNT CREATION TESTS
    # -----------------------------------------

    def test_account_creation(self):
        self.assertEqual(
            self.account1.customer_name,
            "Amol",
        )

        self.assertEqual(
            self.account1.balance,
            Decimal("10000.00"),
        )

    def test_unique_account_numbers(self):
        self.assertNotEqual(
            self.account1.account_number,
            self.account2.account_number,
        )

    # -----------------------------------------
    # AUTHENTICATION TESTS
    # -----------------------------------------

    def test_valid_pin(self):
        account = self.bank.authenticate(
            self.account1.account_number,
            "1234",
        )

        self.assertEqual(account.customer_name, "Amol")

    def test_invalid_pin(self):
        with self.assertRaises(InvalidPINError):
            self.bank.authenticate(
                self.account1.account_number,
                "9999",
            )

    # -----------------------------------------
    # DEPOSIT TESTS
    # -----------------------------------------

    def test_deposit(self):
        self.bank.deposit(
            self.account1.account_number,
            Decimal("2000.00"),
        )

        self.assertEqual(
            self.account1.balance,
            Decimal("12000.00"),
        )

    def test_negative_deposit(self):
        with self.assertRaises(InvalidAmountError):
            self.bank.deposit(
                self.account1.account_number,
                Decimal("-500.00"),
            )

    # -----------------------------------------
    # WITHDRAWAL TESTS
    # -----------------------------------------

    def test_withdrawal(self):
        self.bank.withdraw(
            self.account1.account_number,
            Decimal("1000.00"),
        )

        self.assertEqual(
            self.account1.balance,
            Decimal("9000.00"),
        )

    def test_insufficient_balance(self):
        with self.assertRaises(InsufficientBalanceError):
            self.bank.withdraw(
                self.account1.account_number,
                Decimal("20000.00"),
            )

    # -----------------------------------------
    # TRANSFER TESTS
    # -----------------------------------------

    def test_transfer(self):
        self.bank.transfer(
            self.account1.account_number,
            self.account2.account_number,
            Decimal("1000.00"),
        )

        self.assertEqual(
            self.account1.balance,
            Decimal("9000.00"),
        )

        self.assertEqual(
            self.account2.balance,
            Decimal("6000.00"),
        )

    def test_transfer_to_same_account(self):
        with self.assertRaises(TransactionError):
            self.bank.transfer(
                self.account1.account_number,
                self.account1.account_number,
                Decimal("500.00"),
            )

    # -----------------------------------------
    # TRANSACTION HISTORY TESTS
    # -----------------------------------------

    def test_transaction_history(self):
        self.bank.deposit(
            self.account1.account_number,
            Decimal("500.00"),
        )

        transactions = list(
            self.bank.get_transactions(
                self.account1.account_number
            )
        )

        self.assertEqual(len(transactions), 1)

    # -----------------------------------------
    # ACCOUNT CLOSURE TESTS
    # -----------------------------------------

    def test_close_account_with_balance(self):
        with self.assertRaises(TransactionError):
            self.bank.close_account(
                self.account1.account_number
            )

    def test_close_zero_balance_account(self):
        self.bank.withdraw(
            self.account1.account_number,
            Decimal("10000.00"),
        )

        self.bank.close_account(
            self.account1.account_number
        )

        with self.assertRaises(AccountInactiveError):
            self.bank.get_account(
                self.account1.account_number
            )

    # -----------------------------------------
    # ACCOUNT LOOKUP TEST
    # -----------------------------------------

    def test_account_not_found(self):
        with self.assertRaises(AccountNotFoundError):
            self.bank.get_account("9999999999")


# ---------------------------------------------
# TEST EXECUTION
# ---------------------------------------------

if __name__ == "__main__":
    unittest.main(verbosity=2)
