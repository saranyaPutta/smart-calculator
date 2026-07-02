"""
display.py

Handles all console output for the Smart Calculator.
This module is responsible only for displaying information.
"""

import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


SEPARATOR = "=" * 50
#==================================================

def show_menu():
    """Display the calculator menu."""
    print("\n===== Smart Calculator =====")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus (%)")
    print("6. Power (**)")
    print("7. Floor Division (//)")
    print("8. Percentage")
    print("9. Square Root")
    print("0. Exit")


def display_result(result):
    """Display the calculation result."""
    print(SEPARATOR)
    print(f"✅ Result: {result}")
    print(SEPARATOR)


def display_error(message):
    """Display an error message."""
    print(SEPARATOR)
    print(f"❌ {message}")
    print(SEPARATOR)


def display_exit_message():
    """Display the exit message."""
    print(SEPARATOR)
    print("💖 Thank you for using Smart Calculator!💕")
    print(SEPARATOR)