"""
input_handler.py

Handles all user input for the Smart Calculator.
Responsible only for reading and validating input.
"""

from calculator.display import display_error


def get_choice():
    """
    Read the user's menu choice.
    """
    return input("\nEnter your choice: ").strip()


def get_numbers():
    """
    Read two numbers from the user.

    Returns:
        tuple(float, float) if valid
        tuple(None, None) if invalid
    """
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1, num2

    except ValueError:
        display_error("Invalid input! Please enter valid numbers.")
        return None, None


def get_single_number():
    """
    Read one number from the user.

    Returns:
        float if valid
        None if invalid
    """
    try:
        return float(input("Enter a number: "))

    except ValueError:
        display_error("Invalid input! Please enter a valid number.")
        return None