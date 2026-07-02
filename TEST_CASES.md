# 🧪 Smart Calculator Test Cases

> **Automatically generated documentation**

This document is automatically generated from `tests/test_data.py`.

The reusable test data acts as the **Single Source of Truth (SSOT)** for:

- Unit Tests
- Screenshot Generation
- Test Case Documentation

---

## 📊 Summary

| Operation | Test Cases |
|-----------|-----------:|
| Addition | 4 |
| Subtraction | 3 |
| Multiplication | 3 |
| Division | 3 |
| Modulus | 2 |
| Power | 2 |
| Floor Division | 2 |
| Percentage | 2 |
| Square Root | 3 |

**Total Test Cases: 24**


---


## Addition

| Test ID | Scenario | Input | Expected Result | Screenshot |
|---------|----------|-------|-----------------|------------|
| ADD-001 | Add two positive numbers | 10, 20 | 30 | ✅ |
| ADD-002 | Add equal numbers | 5, 5 | 10 | ❌ |
| ADD-003 | Add negative and positive | -5, 5 | 0 | ❌ |
| ADD-004 | Add zeros | 0, 0 | 0 | ❌ |

---


## Subtraction

| Test ID | Scenario | Input | Expected Result | Screenshot |
|---------|----------|-------|-----------------|------------|
| SUB-001 | Subtract positive numbers | 20, 10 | 10 | ✅ |
| SUB-002 | Subtract larger number | 5, 10 | -5 | ❌ |
| SUB-003 | Subtract zeros | 0, 0 | 0 | ❌ |

---


## Multiplication

| Test ID | Scenario | Input | Expected Result | Screenshot |
|---------|----------|-------|-----------------|------------|
| MUL-001 | Multiply positive numbers | 10, 5 | 50 | ✅ |
| MUL-002 | Multiply negative number | -2, 5 | -10 | ❌ |
| MUL-003 | Multiply by zero | 0, 100 | 0 | ❌ |

---


## Division

| Test ID | Scenario | Input | Expected Result | Screenshot |
|---------|----------|-------|-----------------|------------|
| DIV-001 | Divide positive numbers | 20, 4 | 5 | ✅ |
| DIV-002 | Divide decimal result | 5, 2 | 2.5 | ❌ |
| DIV-003 | Divide by zero | 20, 0 | ❌ Cannot divide by zero. | ✅ |

---


## Modulus

| Test ID | Scenario | Input | Expected Result | Screenshot |
|---------|----------|-------|-----------------|------------|
| MOD-001 | Modulus positive numbers | 20, 3 | 2 | ✅ |
| MOD-002 | Modulus by zero | 20, 0 | ❌ Cannot divide by zero. | ✅ |

---


## Power

| Test ID | Scenario | Input | Expected Result | Screenshot |
|---------|----------|-------|-----------------|------------|
| POW-001 | Power positive numbers | 2, 3 | 8 | ✅ |
| POW-002 | Power zero exponent | 10, 0 | 1 | ❌ |

---


## Floor Division

| Test ID | Scenario | Input | Expected Result | Screenshot |
|---------|----------|-------|-----------------|------------|
| FLR-001 | Floor division | 20, 3 | 6 | ✅ |
| FLR-002 | Floor division by zero | 20, 0 | ❌ Cannot divide by zero. | ✅ |

---


## Percentage

| Test ID | Scenario | Input | Expected Result | Screenshot |
|---------|----------|-------|-----------------|------------|
| PER-001 | Calculate percentage | 25, 100 | 25 | ✅ |
| PER-002 | Percentage by zero | 10, 0 | ❌ Cannot divide by zero. | ✅ |

---


## Square Root

| Test ID | Scenario | Input | Expected Result | Screenshot |
|---------|----------|-------|-----------------|------------|
| SQR-001 | Square root of positive number | 25 | 5 | ✅ |
| SQR-002 | Square root of zero | 0 | 0 | ❌ |
| SQR-003 | Square root of negative number | -25 | ❌ Cannot calculate square root of a negative number. | ✅ |