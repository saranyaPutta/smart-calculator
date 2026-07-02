"""
test_calculator.py

Unit tests for Smart Calculator.
"""

import pytest

from calculator import operations

from tests.helper import case_ids

from tests.test_data import (
    addition_cases,
    subtraction_cases,
    multiplication_cases,
    division_cases,
    modulus_cases,
    power_cases,
    floor_division_cases,
    percentage_cases,
    square_root_cases,
)


# addition_cases:
@pytest.mark.parametrize(
    "case",
    addition_cases,
    ids=case_ids(addition_cases),
)
def test_addition(case):
    assert (
        operations.addition(
            case["num1"],
            case["num2"],
        )
        == case["expected"]
    )


# subtraction_cases:
@pytest.mark.parametrize(
    "case",
    subtraction_cases,
    ids=case_ids(subtraction_cases),
)
def test_subtraction(case):
    assert (
        operations.subtract(
            case["num1"],
            case["num2"],
        )
        == case["expected"]
    )


# multiplication_cases:
@pytest.mark.parametrize(
    "case",
    multiplication_cases,
    ids=case_ids(multiplication_cases),
)
def test_multiplication(case):
    assert (
        operations.multiply(
            case["num1"],
            case["num2"],
        )
        == case["expected"]
    )


# division_cases:
@pytest.mark.parametrize(
    "case",
    division_cases,
    ids=case_ids(division_cases),
)
def test_division(case):
    assert (
        operations.divide(
            case["num1"],
            case["num2"],
        )
        == case["expected"]
    )


# modulus_cases:
@pytest.mark.parametrize(
    "case",
    modulus_cases,
    ids=case_ids(modulus_cases),
)
def test_modulus(case):
    assert (
        operations.modulus(
            case["num1"],
            case["num2"],
        )
        == case["expected"]
    )


# power_cases:
@pytest.mark.parametrize(
    "case",
    power_cases,
    ids=case_ids(power_cases),
)
def test_power(case):
    assert (
        operations.power(
            case["num1"],
            case["num2"],
        )
        == case["expected"]
    )


#  floor_division_cases:
@pytest.mark.parametrize(
    "case",
    floor_division_cases,
    ids=case_ids(floor_division_cases),
)
def test_floor_division(case):
    assert (
        operations.floor_division(
            case["num1"],
            case["num2"],
        )
        == case["expected"]
    )


# percentage_cases:
@pytest.mark.parametrize(
    "case",
    percentage_cases,
    ids=case_ids(percentage_cases),
)
def test_percentage(case):
    assert (
        operations.percentage(
            case["num1"],
            case["num2"],
        )
        == case["expected"]
    )


# square_root_cases:
@pytest.mark.parametrize(
    "case",
    square_root_cases,
    ids=case_ids(square_root_cases),
)
def test_square_root(case):
    assert (
        operations.square_root(
            case["num"],
        )
        == case["expected"]
    )
