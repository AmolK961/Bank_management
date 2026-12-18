
"""
exceptions.py

Custom exception hierarchy for the banking system.

Concepts covered:
- Exception handling
- Custom exceptions
- Inheritance
- Exception hierarchy
"""


# --------------------------------------------------
# 1. BASE CUSTOM EXCEPTION
# --------------------------------------------------

class BankingError(Exception):
    """
    Parent exception for all banking-related errors.

    All custom banking exceptions inherit from this class.
    """
    pass


# --------------------------------------------------
# 2. ACCOUNT EXCEPTIONS
# --------------------------------------------------

class AccountNotFoundError(BankingError):
    """Raised when an account does not exist."""
    pass


class AccountAlreadyExistsError(BankingError):
    """Raised when an account number is already registered."""
    pass


class AccountInactiveError(BankingError):
    """Raised when an operation is attempted on an inactive account."""
    pass


# --------------------------------------------------
# 3. AUTHENTICATION EXCEPTIONS
# --------------------------------------------------

class InvalidPINError(BankingError):
    """Raised when the supplied PIN is incorrect."""
    pass


class AuthenticationError(BankingError):
    """Raised when authentication fails."""
    pass


# --------------------------------------------------
# 4. TRANSACTION EXCEPTIONS
# --------------------------------------------------

class InvalidAmountError(BankingError):
    """Raised when the transaction amount is invalid."""
    pass


class InsufficientBalanceError(BankingError):
    """Raised when the account has insufficient funds."""
    pass


class TransactionError(BankingError):
    """Raised when a transaction cannot be completed."""
    pass


# --------------------------------------------------
# 5. PERMISSION EXCEPTION
# --------------------------------------------------

class PermissionDeniedError(BankingError):
    """Raised when a user lacks permission for an operation."""
    pass
