# Function definitions
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Cannot divide by zero"
    return x / y

# Main calculator loop
def calculator():
    print("🧮 Welcome to the Python Calculator!")
    print("Available operations: +, -, *, /")

    while True:
        # Get user input
        operation = input("Choose an operation (+, -, *, /): ")
        if operation not in ['+', '-', '*', '/']:
            print("Invalid operation. Please try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        # Perform calculation
        if operation == '+':
            result = add(num1, num2)
        elif operation == '-':
            result = subtract(num1, num2)
        elif operation == '*':
            result = multiply(num1, num2)
        elif operation == '/':
            result = divide(num1, num2)

        print(f"Result: {result}")

        # Ask if user wants to continue
        again = input("Do you want to perform another calculation? (yes/no): ").lower()
        if again != 'yes':
            print("Thanks for using the calculator. Goodbye!")
            break

# Run the calculator
calculator()
