"""
operations.py

Contains all mathematical operations used by the Smart Calculator.

This module contains only business logic.
No user input.
No printing.
No menus.
"""

import math


def addition(num1: float, num2: float):
    """Return the sum of two numbers."""
    return num1 + num2


def subtract(num1: float, num2: float):
    """Return the difference of two numbers."""
    return num1 - num2


def multiply(num1: float, num2: float):
    """Return the product of two numbers."""
    return num1 * num2


def divide(num1: float, num2: float):
    """Return the division of two numbers."""
    if num2 == 0:
        return "❌ Cannot divide by zero."

    return num1 / num2


def modulus(num1: float, num2: float):
    """Return the modulus of two numbers."""
    if num2 == 0:
        return "❌ Cannot divide by zero."

    return num1 % num2


def power(num1: float, num2: float):
    """Return num1 raised to the power of num2."""
    return num1 ** num2


def floor_division(num1: float, num2: float):
    """Return the floor division of two numbers."""
    if num2 == 0:
        return "❌ Cannot divide by zero."

    return num1 // num2


def percentage(num1: float, num2: float):
    """Return what percentage num1 is of num2."""
    if num2 == 0:
        return "❌ Cannot divide by zero."

    return (num1 / num2) * 100


def square_root(num: float):
    """Return the square root of a number."""
    if num < 0:
        return "❌ Cannot calculate square root of a negative number."

    return math.sqrt(num)


OPERATIONS = {
    "1": addition,
    "2": subtract,
    "3": multiply,
    "4": divide,
    "5": modulus,
    "6": power,
    "7": floor_division,
    "8": percentage,
}