# 🧮 Smart Calculator

> A professional Python command-line calculator built with clean architecture, automated testing, and documentation automation.

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![Pytest](https://img.shields.io/badge/Testing-Pytest-green.svg)
![Pillow](https://img.shields.io/badge/Image-Pillow-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Version%204-success.svg)

---

# 📖 About

Smart Calculator is a modular Python project developed to demonstrate software engineering and QA automation best practices.

Unlike a basic calculator, this project is organized using a professional package structure, reusable test data, automated unit testing, and automated documentation generation.

The project demonstrates clean coding practices, separation of concerns, reusable architecture, and automation-first design.

---

# ✨ Features

- ✅ Addition
- ✅ Subtraction
- ✅ Multiplication
- ✅ Division
- ✅ Modulus
- ✅ Power
- ✅ Floor Division
- ✅ Percentage
- ✅ Square Root

---

# 🚀 Quick Start

```bash
git clone https://github.com/saranyaPutta/smart-calculator.git

cd smart-calculator

python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt

python main.py
```

---

# 🏗️ Project Structure

```text
smart-calculator/
│
├── calculator/
│   ├── __init__.py
│   ├── operations.py
│   ├── display.py
│   ├── input_handler.py
│   └── app.py
│
├── tests/
│   ├── __init__.py
│   ├── helper.py
│   ├── test_data.py
│   └── test_calculator.py
│
├── tools/
│   ├── __init__.py
│   ├── terminal_to_image.py
│   └── generate_testcases.py
│
├── screenshots/
│
├── README.md
├── TEST_CASES.md
├── requirements.txt
├── LICENSE
├── .gitignore
└── main.py
```

---

# ▶️ Run the Calculator

```bash
python main.py
```

---

# 🧪 Run Unit Tests

```bash
pytest -v
```

Example

```text
24 passed in 0.10s
```

---

# 📸 Generate Screenshots

```bash
python -m tools.generate_screenshots
```

Screenshots are automatically created inside the `screenshots/` folder.

---

# 📋 Generate Test Documentation

```bash
python -m tools.generate_testcases
```

This automatically generates:

```
TEST_CASES.md
```

from the reusable test data.

---

# 📑 Test Documentation

The complete functional test cases are available here:

📄 **[TEST_CASES.md](TEST_CASES.md)**

---

# 🧠 Project Architecture

```text
                    main.py
                       │
                       ▼
                    app.py
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
 display.py    input_handler.py   operations.py
                                        ▲
                                        │
                               test_calculator.py
                                        ▲
                                        │
                                  test_data.py
                 ┌──────────────────────┼─────────────────────┐
                 ▼                      ▼                     ▼
        pytest execution      Screenshot Generator   Test Case Generator
                 │                      │                     │
                 ▼                      ▼                     ▼
           Test Results           PNG Screenshots      TEST_CASES.md
```

---

# 🤖 Automation Tools

| Tool | Purpose |
|------|---------|
| `generate_screenshots.py` | Generates screenshots from reusable test cases |
| `generate_testcases.py` | Generates `TEST_CASES.md` automatically |
| `terminal_to_image.py` | Converts terminal output into PNG images |

---

# 🛠️ Technologies Used

- Python
- Pytest
- Pillow
- Git
- GitHub
- VS Code

---

# 📚 Concepts Demonstrated

- Modular Programming
- Clean Architecture
- Separation of Concerns (SoC)
- Single Responsibility Principle (SRP)
- Python Packages
- Parameterized Testing
- Reusable Test Data
- Documentation Automation
- CLI Automation
- Image Generation

---

# 🚀 Future Enhancements

- Logging
- Exception Logging
- GitHub Actions (CI/CD)
- Docker Support
- GUI Version
- AI-assisted Test Generation

---

# 👩‍💻 Author

**Saranya Putta**

QA Automation Engineer | Python Automation | Learning AI Testing

- GitHub: https://github.com/saranyaPutta
- LinkedIn: https://www.linkedin.com/in/saranya-putta-88a0702b6

---

# 📄 License

This project is licensed under the MIT License.