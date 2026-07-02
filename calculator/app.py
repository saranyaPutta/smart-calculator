"""
app.py

Main controller for the Smart Calculator.

Coordinates:
- User input
- Calculator operations
- Display output
"""

from calculator.display import (
    show_menu,
    display_result,
    display_error,
    display_exit_message,
)

from calculator.input_handler import (
    get_choice,
    get_numbers,
    get_single_number,
)

from calculator.operations import (
    OPERATIONS,
    square_root,
)


def main():
    """Run the Smart Calculator."""

    while True:

        show_menu()

        choice = get_choice()

        if choice == "0":
            display_exit_message()
            break

        elif choice in OPERATIONS:

            num1, num2 = get_numbers()

            if num1 is None:
                continue

            result = OPERATIONS[choice](num1, num2)

            display_result(result)

        elif choice == "9":

            num = get_single_number()

            if num is None:
                continue

            result = square_root(num)

            display_result(result)

        else:

            display_error("Invalid choice. Please select a valid option.")