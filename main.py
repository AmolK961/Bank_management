
"""
main.py

Application entry point.

Responsibilities:
- Import the CLI module.
- Create the application object.
- Start the banking application.
- Handle application-level exceptions.
"""

import sys

from banking_system.cli import BankingCLI


# --------------------------------------------------
# 1. APPLICATION STARTUP FUNCTION
# --------------------------------------------------

def main() -> None:
    """Initialize and run the banking application."""

    try:
        # Create CLI object.
        app = BankingCLI()

        # Start the application.
        app.run()

    except KeyboardInterrupt:
        print("\nApplication interrupted.")

    except Exception as error:
        print(f"\nUnexpected application error: {error}")
        sys.exit(1)


# --------------------------------------------------
# 2. PYTHON ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    main()
