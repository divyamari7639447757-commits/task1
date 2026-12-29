"""
Interactive Calculator & Unit Converter
Beginner Python project.
"""

# Conversion factors are stored in one place.
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}


# Read a number safely. Keep asking until the user enters a valid number.
def read_number(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a number, for example 12 or 3.5.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b

