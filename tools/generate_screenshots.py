"""
generate_screenshots.py

Automatically runs the Smart Calculator using
test data and generates screenshots for documentation.
"""

import subprocess
import sys
import os
from pathlib import Path

env = os.environ.copy()
env["PYTHONUTF8"] = "1"

from tests.helper import (
    build_user_input,
    sanitize_filename,
)

from tests.test_data import ALL_CASES

from tools.terminal_to_image import terminal_to_image


# ==========================================================
# Configuration
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

MAIN_FILE = PROJECT_ROOT / "main.py"

SCREENSHOT_FOLDER = PROJECT_ROOT / "screenshots"


# ==========================================================
# Screenshot Generator
# ==========================================================

def generate_screenshots():

    SCREENSHOT_FOLDER.mkdir(exist_ok=True)

    for case in ALL_CASES:

        if not case["screenshot"]:
            continue

        print(f"Generating: {case['name']}")

        user_input = build_user_input(case)

        process = subprocess.Popen(
            [sys.executable, str(MAIN_FILE)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            env=env,
        )

        output, errors = process.communicate(
            input=user_input
        )

        if errors:
            print(errors)

        filename = (
            sanitize_filename(case["name"])
            + ".png"
        )

        output_path = SCREENSHOT_FOLDER / filename

        terminal_to_image(
            output,
            str(output_path),
        )

    print("\n✅ All screenshots generated successfully!")


# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":
    generate_screenshots()
