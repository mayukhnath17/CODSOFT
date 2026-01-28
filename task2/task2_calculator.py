"""
Task 2: CALCULATOR
A simple calculator with basic arithmetic operations.
"""

def add(a, b):
    """Add two numbers."""
    return a + b

def subtract(a, b):
    """Subtract b from a."""
    return a - b

def multiply(a, b):
    """Multiply two numbers."""
    return a * b

def divide(a, b):
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

def power(a, b):
    """Raise a to the power of b."""
    return a ** b

def modulo(a, b):
    """Return remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a % b

def get_number(prompt):
    """Get a valid number from user input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("✗ Invalid input! Please enter a valid number.")

def main():
    print("="*60)
    print("SIMPLE CALCULATOR")
    print("="*60)
    
    operations = {
        '1': ('Addition', add),
        '2': ('Subtraction', subtract),
        '3': ('Multiplication', multiply),
        '4': ('Division', divide),
        '5': ('Power', power),
        '6': ('Modulo', modulo)
    }
    
    while True:
        print("\nAvailable Operations:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Power (^)")
        print("6. Modulo (%)")
        print("7. Exit")
        print("="*60)
        
        choice = input("\nSelect an operation (1-7): ").strip()
        
        if choice == '7':
            print("\nThank you for using the Calculator!")
            break
        
        if choice not in operations:
            print("✗ Invalid choice! Please select a number between 1-7.")
            continue
        
        operation_name, operation_func = operations[choice]
        
        print(f"\n{operation_name} Operation")
        print("-"*60)
        
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        
        try:
            result = operation_func(num1, num2)
            print(f"\nResult: {num1} {get_symbol(choice)} {num2} = {result}")
        except ValueError as e:
            print(f"\n✗ Error: {e}")
        
        # Ask if user wants to continue
        continue_choice = input("\nDo you want to perform another calculation? (yes/no): ").strip().lower()
        if continue_choice not in ['yes', 'y']:
            print("\nThank you for using the Calculator!")
            break

def get_symbol(choice):
    """Get the symbol for the operation."""
    symbols = {
        '1': '+',
        '2': '-',
        '3': '*',
        '4': '/',
        '5': '^',
        '6': '%'
    }
    return symbols.get(choice, '?')

if __name__ == "__main__":
    main()
