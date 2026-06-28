def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

def modulus(a, b):
    if b == 0:
        raise ValueError("Cannot perform modulus by zero!")
    return a % b

def power(a, b):
    return a ** b

OPERATIONS = {
    "1": ("Addition (+)", add),
    "2": ("Subtraction (-)", subtract),
    "3": ("Multiplication (*)", multiply),
    "4": ("Division (/)", divide),
    "5": ("Modulus (%)", modulus),
    "6": ("Power (**)", power),
}

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ✗ Invalid input. Please enter a valid number.\n")

def get_operation():
    print("\n  ┌─────────────────────────────┐")
    print("  │       SELECT OPERATION       │")
    print("  ├─────────────────────────────┤")
    for key, (name, _) in OPERATIONS.items():
        print(f"  │  {key}. {name:<25}│")
    print("  └─────────────────────────────┘")
    while True:
        choice = input("\n  Enter your choice (1-6): ").strip()
        if choice in OPERATIONS:
            return choice
        print("  ✗ Invalid choice. Please enter a number between 1 and 6.")

def format_number(n):
    return int(n) if n == int(n) else round(n, 10)

def main():
    print("\n" + "═" * 40)
    print("        🧮  PYTHON CALCULATOR  🧮")
    print("═" * 40)

    while True:
        # Get inputs
        print("\n  📥 Enter the two numbers:")
        num1 = get_number("     First number  : ")
        num2 = get_number("     Second number : ")

        # Get operation
        choice = get_operation()
        op_name, op_func = OPERATIONS[choice]

        # Perform calculation
        print("\n" + "─" * 40)
        try:
            result = op_func(num1, num2)
            symbol = op_name.split("(")[1].replace(")", "")
            print(f"  ✅  {format_number(num1)} {symbol} {format_number(num2)} = {format_number(result)}")
        except ValueError as e:
            print(f"  ❌  Error: {e}")
        print("─" * 40)

        # Ask to continue
        again = input("\n  🔄 Calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("\n  👋 Thanks for using Python Calculator! Goodbye.\n")
            break

if __name__ == "__main__":
    main()
