"""
helper.py

Reusable helper functions for calculator tests.
"""


def case_ids(cases):
    """
    Return readable names for pytest reports.

    Example:
        test_addition[Add two positive numbers]
    """
    return [case["name"] for case in cases]


def build_user_input(case):
    """
    Convert a test case into keyboard input
    for the CLI calculator.

    Example output:

    1
    10
    20
    0
    """

    if case["choice"] == "9":
        return (
            f"{case['choice']}\n"
            f"{case['num']}\n"
            "0\n"
        )

    return (
        f"{case['choice']}\n"
        f"{case['num1']}\n"
        f"{case['num2']}\n"
        "0\n"
    )


def sanitize_filename(name):
    """
    Convert a test name into a valid filename.

    Example:

    'Add two positive numbers'

    becomes

    'add_two_positive_numbers'
    """

    return re.sub(r'[^a-zA-Z0-9_]+', '_', name.lower()).strip("_")
