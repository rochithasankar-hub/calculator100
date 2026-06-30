import sys#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("Usage: python3 calculator.py <num1> <num2>")
    sys.exit(1)

a = float(sys.argv[1])
b = float(sys.argv[2])

print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)

if b != 0:
    print("Division =", a / b)
else:
    print("Division = Cannot divide by zero")

a = int(sys.argv[1])
b = int(sys.argv[2])

print("Addition =", a + b)
print("Subtraction =", a - b)
print("Multiplication =", a * b)
print("Division =", a / b)
