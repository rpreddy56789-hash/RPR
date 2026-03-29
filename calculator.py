"""Simple calculator application.

Run as a module to interact with the menu, or import functions for reuse.
"""

from __future__ import annotations

from typing import Callable


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a: float, b: float) -> float:
    return a ** b


def modulus(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot take modulus by zero")
    return a % b


def parse_number(value: str) -> float:
    try:
        return int(value) if value.isdigit() else float(value)
    except ValueError:
        return float(value)


def display_menu() -> None:
    print("\nCalculator menu:")
    print(" 1. Add")
    print(" 2. Subtract")
    print(" 3. Multiply")
    print(" 4. Divide")
    print(" 5. Power")
    print(" 6. Modulus")
    print(" q. Quit")


def get_number(prompt: str) -> float:
    while True:
        value = input(prompt).strip()
        try:
            return parse_number(value)
        except ValueError:
            print("Please enter a valid number.")


def main() -> None:
    operations: dict[str, tuple[str, Callable[[float, float], float]]] = {
        "1": ("Addition", add),
        "2": ("Subtraction", subtract),
        "3": ("Multiplication", multiply),
        "4": ("Division", divide),
        "5": ("Power", power),
        "6": ("Modulus", modulus),
    }

    print("Welcome to the calculator app!")

    while True:
        display_menu()
        choice = input("Choose an option: ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break

        operation = operations.get(choice)
        if not operation:
            print("Unknown option. Enter 1-6 or q to quit.")
            continue

        label, function = operation
        x = get_number("Enter the first number: ")
        y = get_number("Enter the second number: ")

        try:
            result = function(x, y)
        except ValueError as exc:
            print(f"Error: {exc}")
        else:
            print(f"{label} result: {result}")

if __name__ == "__main__":
    main()
