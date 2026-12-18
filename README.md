use command to check bank account

python3 -c "from banking_system.models import *; from decimal import Decimal; a = SavingsAccount('1001', 'Amol', '1234', Decimal('10000')); print('Account:', a.account_number); print('Balance:', a.balance); print('PIN valid:', a.verify_pin('1234')); print('Interest:', a.calculate_interest()); print('Type:', a.get_account_type().value)"


<!-- check utils using  -->
python3 -c "from banking_system.utils import *; from decimal import Decimal; print(format_money(to_decimal('12500.50'))); print('PIN valid:', validate_pin('1234')); print('Amount valid:', validate_amount(Decimal('100'))); tax = create_percentage_calculator(Decimal('18')); print('18% calculation:', format_money(tax(Decimal('1000')))); print('Operation:', apply_operation(lambda x: x * 2, Decimal('500')))"


<!-- check bank details  -->

python3 - <<'PY'
from banking_system.bank import Bank
from banking_system.models import AccountType
from decimal import Decimal

bank = Bank()

# Create two accounts
account1 = bank.create_account(
    "Amol",
    "1234",
    AccountType.SAVINGS,
    Decimal("10000")
)

account2 = bank.create_account(
    "Rahul",
    "5678",
    AccountType.CURRENT,
    Decimal("5000")
)

print("Account 1:", account1.account_number)
print("Account 2:", account2.account_number)

# Authenticate
bank.authenticate(account1.account_number, "1234")
print("Authentication successful!")

# Deposit
bank.deposit(account1.account_number, Decimal("2000"))

# Withdraw
bank.withdraw(account1.account_number, Decimal("500"))

# Transfer
bank.transfer(
    account1.account_number,
    account2.account_number,
    Decimal("1000")
)

# Display balances
print("\nAmol balance:", bank.get_balance(account1.account_number))
print("Rahul balance:", bank.get_balance(account2.account_number))

# Transaction history
print("\nTransaction History:")

for transaction in bank.get_transactions(account1.account_number):
    print(
        transaction.transaction_type.value,
        transaction.amount,
        transaction.description
    )

# Bank report
print("\nBank Report:")
print(bank.generate_report())
PY  




<!-- perform testing using this command  -->

python3 -m unittest discover -s tests -v