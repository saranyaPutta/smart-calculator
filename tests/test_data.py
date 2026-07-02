"""
test_data.py

Contains all test data for the Smart Calculator.

This is the Single Source of Truth (SSOT)
for all calculator test cases.
"""

# ==========================================================
# Addition Test Cases
# ==========================================================

addition_cases = [
    {
        "name": "Add two positive numbers",
        "choice": "1",
        "num1": 10,
        "num2": 20,
        "expected": 30,
        "screenshot": True,
    },
    {
        "name": "Add equal numbers",
        "choice": "1",
        "num1": 5,
        "num2": 5,
        "expected": 10,
        "screenshot": False,
    },
    {
        "name": "Add negative and positive",
        "choice": "1",
        "num1": -5,
        "num2": 5,
        "expected": 0,
        "screenshot": False,
    },
    {
        "name": "Add zeros",
        "choice": "1",
        "num1": 0,
        "num2": 0,
        "expected": 0,
        "screenshot": False,
    },
]

# ==========================================================
# Subtraction Test Cases
# ==========================================================

subtraction_cases = [
    {
        "name": "Subtract positive numbers",
        "choice": "2",
        "num1": 20,
        "num2": 10,
        "expected": 10,
        "screenshot": True,
    },
    {
        "name": "Subtract larger number",
        "choice": "2",
        "num1": 5,
        "num2": 10,
        "expected": -5,
        "screenshot": False,
    },
    {
        "name": "Subtract zeros",
        "choice": "2",
        "num1": 0,
        "num2": 0,
        "expected": 0,
        "screenshot": False,
    },
]

# ==========================================================
# Multiplication Test Cases
# ==========================================================

multiplication_cases = [
    {
        "name": "Multiply positive numbers",
        "choice": "3",
        "num1": 10,
        "num2": 5,
        "expected": 50,
        "screenshot": True,
    },
    {
        "name": "Multiply negative number",
        "choice": "3",
        "num1": -2,
        "num2": 5,
        "expected": -10,
        "screenshot": False,
    },
    {
        "name": "Multiply by zero",
        "choice": "3",
        "num1": 0,
        "num2": 100,
        "expected": 0,
        "screenshot": False,
    },
]

# ==========================================================
# Division Test Cases
# ==========================================================

division_cases = [
    {
        "name": "Divide positive numbers",
        "choice": "4",
        "num1": 20,
        "num2": 4,
        "expected": 5,
        "screenshot": True,
    },
    {
        "name": "Divide decimal result",
        "choice": "4",
        "num1": 5,
        "num2": 2,
        "expected": 2.5,
        "screenshot": False,
    },
    {
        "name": "Divide by zero",
        "choice": "4",
        "num1": 20,
        "num2": 0,
        "expected": "❌ Cannot divide by zero.",
        "screenshot": True,
    },
]

# ==========================================================
# Modulus Test Cases
# ==========================================================

modulus_cases = [
    {
        "name": "Modulus positive numbers",
        "choice": "5",
        "num1": 20,
        "num2": 3,
        "expected": 2,
        "screenshot": True,
    },
    {
        "name": "Modulus by zero",
        "choice": "5",
        "num1": 20,
        "num2": 0,
        "expected": "❌ Cannot divide by zero.",
        "screenshot": True,
    },
]

# ==========================================================
# Power Test Cases
# ==========================================================

power_cases = [
    {
        "name": "Power positive numbers",
        "choice": "6",
        "num1": 2,
        "num2": 3,
        "expected": 8,
        "screenshot": True,
    },
    {
        "name": "Power zero exponent",
        "choice": "6",
        "num1": 10,
        "num2": 0,
        "expected": 1,
        "screenshot": False,
    },
]

# ==========================================================
# Floor Division Test Cases
# ==========================================================

floor_division_cases = [
    {
        "name": "Floor division",
        "choice": "7",
        "num1": 20,
        "num2": 3,
        "expected": 6,
        "screenshot": True,
    },
    {
        "name": "Floor division by zero",
        "choice": "7",
        "num1": 20,
        "num2": 0,
        "expected": "❌ Cannot divide by zero.",
        "screenshot": True,
    },
]

# ==========================================================
# Percentage Test Cases
# ==========================================================

percentage_cases = [
    {
        "name": "Calculate percentage",
        "choice": "8",
        "num1": 25,
        "num2": 100,
        "expected": 25,
        "screenshot": True,
    },
    {
        "name": "Percentage by zero",
        "choice": "8",
        "num1": 10,
        "num2": 0,
        "expected": "❌ Cannot divide by zero.",
        "screenshot": True,
    },
]

# ==========================================================
# Square Root Test Cases
# ==========================================================

square_root_cases = [
    {
        "name": "Square root of positive number",
        "choice": "9",
        "num": 25,
        "expected": 5,
        "screenshot": True,
    },
    {
        "name": "Square root of zero",
        "choice": "9",
        "num": 0,
        "expected": 0,
        "screenshot": False,
    },
    {
        "name": "Square root of negative number",
        "choice": "9",
        "num": -25,
        "expected": "❌ Cannot calculate square root of a negative number.",
        "screenshot": True,
    },
]

# ==========================================================
# Master List (Single Source of Truth)
# ==========================================================

ALL_CASES = (
    addition_cases
    + subtraction_cases
    + multiplication_cases
    + division_cases
    + modulus_cases
    + power_cases
    + floor_division_cases
    + percentage_cases
    + square_root_cases
)