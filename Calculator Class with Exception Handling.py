class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            print("Error: Cannot divide by zero")


cal = Calculator()

while True:

    print("\n--- Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 5:
            print("Calculator closed")
            break

        if choice not in [1, 2, 3, 4]:
            print("Invalid choice")
            continue

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == 1:
            print("Result:", cal.add(a, b))

        elif choice == 2:
            print("Result:", cal.subtract(a, b))

        elif choice == 3:
            print("Result:", cal.multiply(a, b))

        elif choice == 4:
            result = cal.divide(a, b)
            if result is not None:
                print("Result:", result)

    except ValueError:
        print("Error: Please enter valid numbers")
