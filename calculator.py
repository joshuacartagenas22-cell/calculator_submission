def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero."
    return a / b

print("=== Calculator App ===")

while True:
    try:
        first = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        second = float(input("Enter second number: "))

        if operator == "+":
            result = add(first, second)
        elif operator == "-":
            result = subtract(first, second)
        elif operator == "*":
            result = multiply(first, second)
        elif operator == "/":
            result = divide(first, second)
        else:
            result = "Invalid operator."

        print("Result:", result)

    except ValueError:
        print("Invalid number. Please enter a number.")

    again = input("Calculate again? (y/n): ").lower()
    if again != "y":
        print("Calculator closed.")
        break
