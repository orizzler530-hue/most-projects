# python calc

import math
from fractions import Fraction


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number. Please enter a number.")


def round_num(result):
    if result % 1 == 0:
        return result
    print("Original result:", result)
    answer = input("Would you like to round this result? (y/n): ").strip().lower()
    if answer != "y":
        return result
    while True:
        try:
            places = int(input("How many decimal places?: "))
            if places >= 0:
                return round(result, places)
            print("Enter zero or a positive number of decimal places.")
        except ValueError:
            print("Enter a whole number of decimal places.")


def ask_again():
    answer = input("\nWould you like to use this calculator again? (y/n): ").strip().lower()
    return answer == "y"


def get_fraction(prompt):
    while True:
        try:
            return Fraction(input(prompt).strip())
        except (ValueError, ZeroDivisionError):
            print("Invalid fraction. Enter a value like 1/2.")


while True:
    op = input(
        "Enter an option (or 'q' to quit):\n"
        "1. Addition\n"
        "2. Multiplication\n"
        "3. Subtraction\n"
        "4. Division\n"
        "5. Absolute value\n"
        "6. Round a number (nearest, up, or down)\n"
        "7. Exponentiation (first number raised to the second)\n"
        "8. Square root\n"
        "9. Power (first number raised to the second)\n"
        "10. Show pi\n"
        "11. Percentage (find a percent of a number)\n"
        "12. Fraction calculations (+, -, *, /)\n"
        "\n"
        "Type here: "
    ).lower().strip()

    if op == "q":
        print("See ya!")
        break

    if op in ("pi", "10"):
        print(round_num(math.pi))
        int
        if not ask_again():
            break
        continue

    if op in ("abs", "5", "absolute value"):
        number = get_number("What number would you like to find the absolute value of?: ")
        print(round_num(abs(number)))
        if not ask_again():
            break
        continue

    if op in ("rounding", "round", "6"):
        number = get_number("What number would you like to round?: ")
        while True:
            try:
                places = int(input("How many decimal places?: "))
                if places < 0:
                    print("Enter zero or a positive number of decimal places.")
                    continue
                break
            except ValueError:
                print("Enter a whole number of decimal places.")
        direction = input("Round to nearest, up, or down?: ").strip().lower()
        scale = 10 ** places
        if direction in ("nearest", "round"):
            print(round(number, places))
        elif direction == "up":
            print(math.ceil(number * scale) / scale)
        elif direction == "down":
            print(math.floor(number * scale) / scale)
        else:
            print("Invalid rounding option.")
            continue
        if not ask_again():
            break
        continue

    if op in ("8", "square root"):
        number = get_number("What number would you like to find the square root of?: ")
        if number < 0:
            print("Invalid, cannot find the square root of a negative number")
            continue
        result = math.sqrt(number)
        print(round_num(result))
        if not ask_again():
            break
        continue

    if op in ("11", "percentage", "percent"):
        percent = get_number("What percentage would you like to calculate?: ")
        number = get_number("What number should you find that percentage of?: ")
        print(round_num(percent / 100 * number))
        if not ask_again():
            break
        continue

    if op in ("12", "fraction", "fractions"):
        fraction1 = get_fraction("Enter the first fraction (for example, 1/2): ")
        fraction2 = get_fraction("Enter the second fraction: ")
        fraction_op = input("Choose an operation (+, -, *, /): ").strip()

        fraction_calculations = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b
        }

        if fraction_op not in fraction_calculations:
            print("Invalid fraction operation.")
            continue
        if fraction_op == "/" and fraction2 == 0:
            print("Invalid, cannot divide by zero")
            continue

        result = fraction_calculations[fraction_op](fraction1, fraction2)

        print(round_num(result))
        if not ask_again():
            break
        continue

    if op not in (
        "+", "*", "/", "-", "1", "2", "3", "4", "7", "9",
        "addition", "multiplication", "subtraction", "division", "exponent", "power"
    ):
        print("Invalid option.")
        continue

    num1 = get_number("Enter number one: ")
    num2 = get_number("Enter number two: ")

    aliases = {
        "1": "+", "addition": "+",
        "2": "*", "multiplication": "*",
        "3": "-", "subtraction": "-",
        "4": "/", "division": "/",
        "7": "**", "9": "**", "exponent": "**", "power": "**"
    }
    operation = aliases.get(op, op)
    calculations = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "**": lambda a, b: a ** b
    }

    if operation == "/":
        if num2 == 0:
            print("Invalid, cannot divide by zero")
            continue
        result = num1 / num2
        remainder = num1 % num2
        print(round_num(result), "Remainder:", round_num(remainder))
    else:
        result = calculations[operation](num1, num2)
        print(round_num(result))

    if not ask_again():
        break
