
"""
utils.py

Reusable utility functions for the banking application.

Concepts covered:
- Functions
- Type hints
- Decimal
- Decorators
- Higher-order functions
- Exception handling
- String formatting
"""

from decimal import Decimal, InvalidOperation
from functools import wraps
from time import perf_counter
from typing import Callable, Any


# --------------------------------------------------
# 1. MONEY CONVERSION
# --------------------------------------------------

def to_decimal(amount: str | int | float | Decimal) -> Decimal:
    """
    Convert an amount into Decimal.

    Convert through str() to avoid importing the
    binary floating-point approximation of a float.
    """

    try:
        value = Decimal(str(amount))

        if not value.is_finite():
            raise ValueError("Amount must be a finite number.")

        return value.quantize(Decimal("0.01"))

    except (InvalidOperation, ValueError) as error:
        raise ValueError("Please provide a valid monetary amount.") from error


# --------------------------------------------------
# 2. MONEY FORMATTING
# --------------------------------------------------

def format_money(amount: Decimal) -> str:
    """Format an amount as Indian Rupees."""

    return f"₹{amount:,.2f}"


# --------------------------------------------------
# 3. PIN VALIDATION
# --------------------------------------------------

def validate_pin(pin: str) -> bool:
    """
    Validate a four-digit numeric PIN.

    Returns:
        bool: True when the PIN is valid.
    """

    return isinstance(pin, str) and pin.isdigit() and len(pin) == 4


# --------------------------------------------------
# 4. AMOUNT VALIDATION
# --------------------------------------------------

def validate_amount(amount: Decimal) -> bool:
    """
    Validate a positive monetary amount.

    Zero and negative amounts are rejected.
    """

    return (
        isinstance(amount, Decimal)
        and amount.is_finite()
        and amount > Decimal("0.00")
    )


# --------------------------------------------------
# 5. DECORATOR
# --------------------------------------------------

def execution_time(func: Callable) -> Callable:
    """
    Decorator to measure function execution time.

    A decorator takes a function and returns
    another function with additional behavior.
    """

    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:

        start_time = perf_counter()

        try:
            result = func(*args, **kwargs)
            return result

        finally:
            end_time = perf_counter()

            print(
                f"[PERFORMANCE] {func.__name__} "
                f"executed in {end_time - start_time:.6f} seconds"
            )

    return wrapper


# --------------------------------------------------
# 6. HIGHER-ORDER FUNCTION
# --------------------------------------------------

def apply_operation(
    operation: Callable[[Decimal], Decimal],
    amount: Decimal
) -> Decimal:
    """
    Accept another function as an argument.

    This demonstrates a higher-order function.
    """

    return operation(amount)


# --------------------------------------------------
# 7. CLOSURE
# --------------------------------------------------

def create_percentage_calculator(percentage: Decimal) -> Callable:
    """
    Create a calculator that remembers a percentage.

    The inner function uses a variable from its
    enclosing function. This is a closure.
    """

    def calculate(amount: Decimal) -> Decimal:
        return (
            amount * percentage / Decimal("100")
        ).quantize(Decimal("0.01"))

    return calculate
