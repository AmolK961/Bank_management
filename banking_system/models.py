# Python Banking Management System

A command-line Banking Management System built using pure Python. This project demonstrates practical Python programming, Object-Oriented Programming (OOP), account management, transaction processing, authentication, exception handling, and unit testing.

## Project Features

### Customer Operations
- Create Savings and Current accounts.
- PIN-based customer authentication.
- Check account balance.
- Deposit money.
- Withdraw money.
- Transfer money between accounts.
- View transaction history.
- Calculate savings account interest.

### Administrator Operations
- Admin authentication.
- View all customer accounts.
- Search customer accounts.
- Generate banking reports.
- Close customer accounts.

### Technical Features
- Object-Oriented Programming.
- Encapsulation, Inheritance, Abstraction, and Polymorphism.
- Abstract Base Classes.
- Dataclasses and Enumerations.
- Dictionary, List, and Set data structures.
- Decimal-based monetary calculations.
- Secure PIN hashing using PBKDF2.
- Custom exception handling.
- Generator functions.
- Decorators.
- Higher-order functions and closures.
- Factory-based account creation.
- Unit testing with Python unittest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core programming language |
| Decimal | Accurate monetary calculations |
| Dataclasses | Transaction data models |
| Enum | Account and transaction types |
| Hashlib | PIN hashing |
| Secrets | Secure random values |
| Unittest | Automated testing |

No third-party packages or database are required.

## Database Information

This project currently does not use any database.

All application data is maintained in memory using:

- Dictionary (`dict`) – Account storage.
- List (`list`) – Transaction records.
- Set (`set`) – Closed account tracking.

**Important:** All account and transaction data is lost when the application terminates.

Database integration can be introduced as a future enhancement using SQLite, PostgreSQL, or MySQL.

## Project Structure

```text
python_banking_interview/
│
├── main.py
├── README.md
│
├── banking_system/
│   ├── __init__.py
│   ├── models.py
│   ├── bank.py
│   ├── cli.py
│   ├── utils.py
│   ├── exceptions.py
│   ├── singleton.py
│   └── factories.py
│
└── tests/
    ├── __init__.py
    └── test_bank.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd python_banking_interview
```

### 3. Check Python version

```bash
python3 --version
```

Python 3.10 or later is recommended.

### 4. Create a virtual environment (optional)

```bash
python3 -m venv venv
```

### 5. Activate the virtual environment

For Linux and macOS:

```bash
source venv/bin/activate
```

For Windows:

```powershell
venv\Scripts\activate
```

### 6. Run the application

```bash
python3 main.py
```

## Testing

The project uses Python's built-in `unittest` framework.

No external testing package is required.

### 1. Run all unit tests

```bash
python3 -m unittest discover -s tests -v
```

### 2. Run tests with short output

```bash
python3 -m unittest discover -s tests
```

### 3. Run a specific test module

```bash
python3 -m unittest tests.test_bank -v
```

### 4. Check Python syntax across the repository

```bash
python3 -m compileall -q .
```

### 5. Check individual modules

```bash
python3 -m py_compile main.py banking_system/*.py tests/*.py
```

### 6. Run the test suite with detailed output

```bash
python3 -m unittest discover -s tests -v
```

### 7. Run the application after testing

```bash
python3 main.py
```

## Test Coverage

The current test suite covers the following banking operations:

- Account creation.
- Unique account number generation.
- Customer authentication.
- Deposit operations.
- Invalid deposit amounts.
- Withdrawal operations.
- Insufficient balance handling.
- Money transfers.
- Same-account transfer validation.
- Transaction history.
- Account closure.
- Account not found handling.

## Default Admin Credentials

For local demonstration only:

```text
Username: admin
Password: admin123
```

**Security Warning:** These credentials are hardcoded demonstration credentials. A production application should use secure configuration and proper authentication controls.

## Object-Oriented Programming Concepts

| Concept | Implementation |
|---|---|
| Encapsulation | Private account balance and account status |
| Inheritance | SavingsAccount and CurrentAccount |
| Abstraction | Abstract Account class |
| Polymorphism | Account-specific interest calculation |
| Composition | Bank manages accounts and transactions |

## Design Patterns

The project includes a design-pattern learning track:

1. Singleton Pattern
2. Factory Pattern
3. Strategy Pattern
4. Builder Pattern
5. Observer Pattern
6. Repository Pattern

These patterns are being explored progressively as part of Python development and interview preparation.

## Future Enhancements

- SQLite database integration.
- PostgreSQL or MySQL support.
- FastAPI REST API.
- Role-based access control.
- Improved authentication and authorization.
- Logging and audit trails.
- Transaction concurrency handling.
- GUI or web-based interface.
- Additional design patterns.
- Expanded unit test coverage.

## Project Limitations

This is an educational command-line application, not a production banking platform.

- No database or persistent storage.
- Data resets when the program exits.
- No external banking API integration.
- Simplified interest calculation.
- Demonstration admin credentials.
- No production-grade transaction concurrency controls.

## Learning Objectives

This project helps demonstrate practical knowledge of:

- Python fundamentals.
- Object-Oriented Programming.
- Data structures and algorithms.
- Exception handling.
- Modular programming.
- Software design principles.
- Unit testing.
- Clean code and maintainability.

---

**Developed using Python | Banking Management System | Python Developer Preparation**