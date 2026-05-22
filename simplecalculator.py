# Calculator Program

# Functions for operations
def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error! Division by zero is not allowed."
    return a / b


# Main program
print("=== Simple Calculator ===")

while True:
    # Display menu
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    # User chooses operation
    choice = input("Choose operation: ")

    # Exit option
    if choice == "5":
        print("Calculator closed.")
        break

    # Check valid input
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice! Please select from 1 to 5.")
        continue

    # User enters numbers
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Perform operation
    if choice == "1":
        result = addition(num1, num2)

    elif choice == "2":
        result = subtraction(num1, num2)

    elif choice == "3":
        result = multiplication(num1, num2)

    elif choice == "4":
        result = division(num1, num2)

    # Display result
    print("Result =", result)