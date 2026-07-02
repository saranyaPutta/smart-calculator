"""
generate_testcases.py

Automatically generates TEST_CASES.md
from the reusable test data.

Single Source of Truth (SSOT):
    tests/test_data.py
"""

from pathlib import Path

from tests.test_data import ALL_CASES


PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = PROJECT_ROOT / "TEST_CASES.md"


# Mapping menu choice -> (Section Name, Test ID Prefix)
OPERATION_MAP = {
    "1": ("Addition", "ADD"),
    "2": ("Subtraction", "SUB"),
    "3": ("Multiplication", "MUL"),
    "4": ("Division", "DIV"),
    "5": ("Modulus", "MOD"),
    "6": ("Power", "POW"),
    "7": ("Floor Division", "FLR"),
    "8": ("Percentage", "PER"),
    "9": ("Square Root", "SQR"),
}


def format_input(case):
    """Return formatted input for the documentation."""

    if case["choice"] == "9":
        return str(case["num"])

    return f'{case["num1"]}, {case["num2"]}'


def group_cases():
    """Group test cases by operation."""

    grouped = {}

    for case in ALL_CASES:
        operation, prefix = OPERATION_MAP[case["choice"]]

        grouped.setdefault(
            operation,
            {
                "prefix": prefix,
                "cases": [],
            },
        )

        grouped[operation]["cases"].append(case)

    return grouped


def generate_testcases():
    """Generate TEST_CASES.md."""

    grouped_cases = group_cases()

    lines = []

    lines.append("# 🧪 Smart Calculator Test Cases\n")

    lines.append(
        "> **Automatically generated documentation**\n"
    )

    lines.append(
        "This document is automatically generated from "
        "`tests/test_data.py`.\n"
    )

    lines.append(
        "The reusable test data acts as the **Single Source of Truth (SSOT)** "
        "for:\n"
    )

    lines.append("- Unit Tests")
    lines.append("- Screenshot Generation")
    lines.append("- Test Case Documentation\n")

    lines.append("---\n")

    lines.append("## 📊 Summary\n")

    lines.append("| Operation | Test Cases |")
    lines.append("|-----------|-----------:|")

    total = 0

    for operation, data in grouped_cases.items():
        count = len(data["cases"])
        total += count
        lines.append(f"| {operation} | {count} |")

    lines.append(f"\n**Total Test Cases: {total}**\n")

    for operation, data in grouped_cases.items():

        prefix = data["prefix"]
        cases = data["cases"]

        lines.append("\n---\n")
        lines.append(f"\n## {operation}\n")

        lines.append(
            "| Test ID | Scenario | Input | Expected Result | Screenshot |"
        )

        lines.append(
            "|---------|----------|-------|-----------------|------------|"
        )

        for index, case in enumerate(cases, start=1):

            screenshot = "✅" if case["screenshot"] else "❌"

            lines.append(
                f"| {prefix}-{index:03} | "
                f"{case['name']} | "
                f"{format_input(case)} | "
                f"{case['expected']} | "
                f"{screenshot} |"
            )

    OUTPUT_FILE.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )

    print("✅ TEST_CASES.md generated successfully!")


if __name__ == "__main__":
    generate_testcases()