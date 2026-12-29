# Interactive Calculator & Unit Converter

A beginner-friendly, menu-driven command-line Python project. It performs basic arithmetic and converts common units.

## Features

### Calculator
- Addition
- Subtraction
- Multiplication
- Division
- Prevents division by zero

### Unit converter
- Kilometres to miles
- Celsius to Fahrenheit
- Kilograms to pounds

### Input validation
- Re-prompts when the user enters text instead of a number.
- Handles invalid menu choices without crashing.
- Continues showing the menu until the user chooses Quit.

## Requirements

- Python 3.10 or newer
- VS Code, IDLE, or another text editor

No external Python packages are required.

## How to run

1. Download or clone this project.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python calculator.py
   ```

   On some systems, use:

   ```bash
   python3 calculator.py
   ```

## Main menu

```text
1. Add
2. Subtract
3. Multiply
4. Divide
5. Convert Units
6. Quit
```

Choose option `5` to open the unit conversion menu.

## Conversion factors

- 1 kilometre = 0.621371 miles
- Fahrenheit = Celsius × 9 / 5 + 32
- 1 kilogram = 2.20462 pounds

The conversion factors are stored in `CONVERSION_FACTORS` near the top of `calculator.py` so they can be updated in one place.

## Example run

```text
===== Interactive Calculator & Unit Converter =====
1. Add
2. Subtract
3. Multiply
4. Divide
5. Convert Units
6. Quit
Choose an option (1-6): 1
Enter the first number: 10
Enter the second number: 5
Result: 15.0
```

## Testing checklist

Try these cases before submitting:

1. Add `10` and `5` — expected result: `15.0`.
2. Subtract `10` and `5` — expected result: `5.0`.
3. Multiply `4` and `3` — expected result: `12.0`.
4. Divide `10` by `2` — expected result: `5.0`.
5. Divide by `0` — should display `Cannot divide by zero.`
6. Enter letters such as `abc` when asked for a number — should ask again.
7. Convert `1` kilometre — should display approximately `0.6214 miles`.
8. Convert `0` Celsius — should display `32.00 F`.
9. Convert `1` kilogram — should display approximately `2.2046 pounds`.
10. Enter an invalid menu choice — should show a friendly message.
11. Choose `6` — the program should exit.

## Project files

- `calculator.py` — complete Python source code.
- `README.md` — project overview, setup, features, and testing instructions.

## Notes

This project implements the arithmetic and unit conversions listed in the learner guide. The guide mentions currency conversion in its overview, but it does not provide a currency pair, exchange-rate source, or rate-handling requirements. Therefore, currency conversion is not included in this version.
